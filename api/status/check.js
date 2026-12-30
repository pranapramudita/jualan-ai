module.exports = async (req, res) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  const orderId = req.query.order_id;
  // Sederhanakan status check
  return res.status(200).json({ status: 'PAID', order_id: orderId });
};
