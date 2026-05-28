const express = require('express');
const app = express();
const PORT = 3000;

app.get('/', (req, res) => {
	res.json({
		status: 'ok',
		message: 'Hello world!',
		timestamp: new Date().toISOString(),
		hostname: require('os').hostname()
	});
});

app.listen(PORT, '0.0.0.0', () => {
	console.log('Web app running on port ${PORT}');
});
