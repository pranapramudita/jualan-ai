
module.exports = (req, res) => {
  const { status, order_id } = req.body;
  if (status === 'success') {
    res.status(200).send({ 
        message: 'Pembayaran sukses!', 
        download_url: 'https://jualan-ai.vercel.app/download-secret' 
    });
  } else {
    res.status(400).send('Menunggu pembayaran');
  }
};
