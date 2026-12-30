module.exports = async (req, res) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  const orderId = req.query.order_id;
  
  if (!orderId) {
    return res.status(400).json({ status: false, message: 'Missing order_id' });
  }

  const API_KEY = "1LPTS7TZQ8jT4R5H6bZSKxXGY31vNwbf0bmrFAit";
  const MERCHANT_ID = "179856271282";

  try {
    const response = await fetch(`https://klikqris.com/api/pulse/status/${orderId}`, {
      method: 'GET',
      headers: {
        'id_merchant': MERCHANT_ID,
        'x-api-key': API_KEY
      }
    });
    const result = await response.json();
    
    if (result && result.status && result.data) {
      const txStatus = result.data.status;
      if (txStatus === 'PAID') {
        return res.status(200).json({ status: 'PAID' });
      }
    }

    return res.status(200).json({ status: 'PENDING' });
  } catch (err) {
    return res.status(200).json({ status: 'PENDING', error: err.message });
  }
};
