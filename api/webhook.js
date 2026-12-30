const crypto = require('crypto');

module.exports = (req, res) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  if (req.method !== 'POST') {
    return res.status(405).send('Method not allowed');
  }

  const API_KEY = "1LPTS7TZQ8jT4R5H6bZSKxXGY31vNwbf0bmrFAit";
  const MERCHANT_ID = "179856271282";
  
  const payload = req.body;
  const signature = payload.signature || '';
  const orderId = payload.order_id || '';
  const totalAmount = payload.total_amount || 20000;

  const expectedSig = crypto
    .createHmac('sha256', API_KEY)
    .update(`${MERCHANT_ID}|${orderId}|${parseInt(totalAmount)}`)
    .digest('hex');

  if (!crypto.timingSafeEqual(Buffer.from(expectedSig), Buffer.from(signature))) {
    return res.status(403).send('Invalid signature');
  }

  if (payload.status === 'PAID') {
    console.log(`Order ${orderId} lunas! Payer: ${payload.payer_name}`);
  }

  return res.status(200).send('OK');
};
