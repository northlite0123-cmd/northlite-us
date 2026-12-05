require('dotenv').config();

module.exports = function() {
  return {
    WEB3FORMS_ACCESS_KEY: process.env.WEB3FORMS_ACCESS_KEY || 'YOUR_WEB3FORMS_ACCESS_KEY_HERE',
    CAL_COM_USERNAME: process.env.CAL_COM_USERNAME || 'YOUR_CAL_COM_USERNAME_HERE',
    HUBSPOT_PORTAL_ID: process.env.HUBSPOT_PORTAL_ID || 'YOUR_HUBSPOT_PORTAL_ID',
    SITE_URL: (process.env.SITE_URL || 'https://northlite.us').replace(/\/+$/, '')
  };
};
