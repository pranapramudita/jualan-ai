const crypto = require('crypto');

module.exports = async (req, res) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  if (req.method !== 'POST') {
    return res.status(405).send('Method not allowed');
  }

  try {
    const API_KEYS = [
      "1LPTS7TZQ8jT4R5H6bZSKxXGY31vNwbf0bmrFAit",
      "sk_sandbox_SrpFJJgBh7o0u6V2ol8tYVA5fDNtddb23wR4mOhEXmFkuzDZP9a7kZ"
    ];
    const MERCHANT_ID = "179856271282";
    
    const payload = req.body || {};
    const signature = payload.signature || '';
    const orderId = payload.order_id || '';
    const totalAmount = payload.total_amount || 1000;

    let isValid = false;
    for (const key of API_KEYS) {
      const expectedSig = crypto
        .createHmac('sha256', key)
        .update(`${MERCHANT_ID}|${orderId}|${parseInt(totalAmount)}`)
        .digest('hex');

      if (signature && crypto.timingSafeEqual(Buffer.from(expectedSig), Buffer.from(signature))) {
        isValid = true;
        break;
      }
    }

    // Catat log payload masuk ke file atau console untuk debugging
    console.log("WEBHOOK RECEIVED:", JSON.stringify(payload));

    if (payload.status === 'PAID') {
      console.log(`ORDER ${orderId} BERHASIL DIBAYAR OLEH ${payload.payer_name || 'Customer'}`);
    }

    return res.status(200).send('OK');
  } catch (err) {
    console.error("WEBHOOK ERROR:", err);
    return res.status(200).send('OK');
  }
};
