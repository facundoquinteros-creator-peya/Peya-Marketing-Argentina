const { execSync } = require('child_process');
const fs = require('fs');
const path = require('path');

async function uploadToGoogleSlides(pptxPath, title) {
  if (!fs.existsSync(pptxPath)) {
    throw new Error(`No se encontró el archivo PPTX en: ${pptxPath}`);
  }

  const presentationTitle = title || path.basename(pptxPath, path.extname(pptxPath));
  console.log(`Subiendo "${presentationTitle}" a Google Drive como Google Slides...`);

  let token = '';
  try {
    token = execSync('gcloud auth print-access-token', { encoding: 'utf8' }).trim();
  } catch (err) {
    // Fallback clasprc
    const clasprcPath = 'C:\\Users\\facundo.quinteros\\.clasprc.json';
    if (fs.existsSync(clasprcPath)) {
      const clasprc = JSON.parse(fs.readFileSync(clasprcPath, 'utf8'));
      const t = clasprc.tokens && clasprc.tokens.default;
      if (t && t.refresh_token) {
        const ref = await fetch('https://oauth2.googleapis.com/token', {
          method: 'POST',
          headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
          body: new URLSearchParams({
            client_id: t.client_id,
            client_secret: t.client_secret,
            refresh_token: t.refresh_token,
            grant_type: 'refresh_token'
          })
        });
        const refData = await ref.json();
        token = refData.access_token;
      }
    }
  }

  if (!token) {
    throw new Error('No se pudo obtener un token de acceso de Google.');
  }

  const fileBuffer = fs.readFileSync(pptxPath);
  const metadata = {
    name: presentationTitle,
    mimeType: 'application/vnd.google-apps.presentation'
  };

  const boundary = '-------314159265358979323846';
  const delimiter = '\r\n--' + boundary + '\r\n';
  const closeDelim = '\r\n--' + boundary + '--';

  const metaPart = Buffer.from(
    delimiter +
    'Content-Type: application/json; charset=UTF-8\r\n\r\n' +
    JSON.stringify(metadata) +
    delimiter +
    'Content-Type: application/vnd.openxmlformats-officedocument.presentationml.presentation\r\n\r\n'
  );
  const endPart = Buffer.from(closeDelim);
  const body = Buffer.concat([metaPart, fileBuffer, endPart]);

  const uploadRes = await fetch('https://www.googleapis.com/upload/drive/v3/files?uploadType=multipart', {
    method: 'POST',
    headers: {
      'Authorization': 'Bearer ' + token,
      'Content-Type': 'multipart/related; boundary=' + boundary
    },
    body: body
  });

  const data = await uploadRes.json();
  if (!data.id) {
    throw new Error('Error al subir a Google Drive: ' + JSON.stringify(data));
  }

  const presentationId = data.id;

  // Compartir con dominio pedidosya.com
  try {
    await fetch(`https://www.googleapis.com/drive/v3/files/${presentationId}/permissions`, {
      method: 'POST',
      headers: {
        'Authorization': 'Bearer ' + token,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        role: 'reader',
        type: 'domain',
        domain: 'pedidosya.com'
      })
    });
  } catch (err) {
    console.warn('Advertencia de permisos:', err.message);
  }

  const liveUrl = `https://docs.google.com/presentation/d/${presentationId}/edit?authuser=facundo.quinteros@pedidosya.com`;

  console.log(`\n✅ Google Slides creado con éxito!`);
  console.log(`ID: ${presentationId}`);
  console.log(`URL: ${liveUrl}\n`);

  return { id: presentationId, url: liveUrl };
}

if (require.main === module) {
  const args = process.argv.slice(2);
  if (args.length === 0) {
    console.error('Uso: node upload_to_slides.cjs <archivo.pptx> [titulo]');
    process.exit(1);
  }
  uploadToGoogleSlides(args[0], args[1]).catch(e => {
    console.error('Error:', e.message);
    process.exit(1);
  });
}

module.exports = { uploadToGoogleSlides };
