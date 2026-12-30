module.exports = async (req, res) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  const orderId = req.query.order_id;
  
  if (!orderId) {
    return res.status(400).json({ status: false, message: 'Missing order_id' });
  }

  const API_KEY = "1LPTS7TZQ8jT4R5H6bZSKxXGY31vNwbf0bmrFAit";
  const MERCHANT_ID = "179856271282";

  try {
    // Cek status langsung ke API KlikQRIS (Live & Sandbox fallback)
    const endpoints = [
      `https://klikqris.com/api/pulse/status/${orderId}`,
      `https://klikqris.com/api/pulse/sandbox/status/${orderId}`
    ];

    for (const url of endpoints) {
      try {
        const response = await fetch(url, {
          method: 'GET',
          headers: {
            'id_merchant': MERCHANT_ID,
            'x-api-key': API_KEY
          }
        });
        const data = await response.json();
        if (data && data.status) {
          // Format respons KlikQRIS biasanya mengembalikan status di dalam data atau status boolean
          const txStatus = data.data ? data.data.status : data.status;
          if (txStatus === 'PAID' || txStatus === true) {
            return res.status(200).json({ status: 'PAID' });
          }
        }
      } catch (e) {
        // lanjut coba endpoint berikutnya
      }
    }

    return res.status(200).json({ status: 'PENDING' });
  } catch (err) {
    return res.status(200).json({ status: 'PENDING', error: err.message });
  }
};
