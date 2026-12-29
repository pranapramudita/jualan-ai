const fetch = require('node-fetch');

module.exports = async (req, res) => {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const API_KEY = "1LPTS7TZQ8jT4R5H6bZSKxXGY31vNwbf0bmrFAit";
  const MERCHANT_ID = "179856271282";
  
  const orderId = 'INV-' + Date.now();
  const payload = {
    order_id: orderId,
    id_merchant: MERCHANT_ID,
    amount: 20000,
    keterangan: 'Pembayaran UMKM Prompt Master Pack',
    callback_url: 'https://jualan-clone.vercel.app/api/webhook'
  };

  try {
    const response = await fetch('https://klikqris.com/api/pulse/create', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'id_merchant': MERCHANT_ID,
        'x-api-key': API_KEY
      },
      body: JSON.stringify(payload)
    });

    const data = await response.json();
    return res.status(200).json(data);
  } catch (err) {
    return res.status(500).json({ status: false, message: err.message });
  }
};
