module.exports = async (req, res) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type');

  if (req.method === 'OPTIONS') {
    return res.status(200).end();
  }

  const API_KEY = "1LPTS7TZQ8jT4R5H6bZSKxXGY31vNwbf0bmrFAit";
  const MERCHANT_ID = "179856271282";
  
  const orderId = 'INV-' + Date.now();
  const payload = {
    order_id: orderId,
    id_merchant: MERCHANT_ID,
    amount: 1000, // Harga uji coba Rp1.000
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
