const express = require('express');
const mongoose = require('mongoose');
const bodyParser = require('body-parser');
const cors = require('cors');

const Dealer = require('./models/Dealer');
const Review = require('./models/Review');

const app = express();
app.use(cors());
app.use(bodyParser.json());

// Connect to MongoDB
mongoose.connect('mongodb://localhost:27017/dealerships');

// Routes
app.get('/fetchDealers', async (req, res) => {
  const dealers = await Dealer.find();
  res.json(dealers);
});

app.get('/fetchDealer/:id', async (req, res) => {
  const dealer = await Dealer.findById(req.params.id);
  res.json(dealer);
});

app.get('/fetchReview/dealer/:id', async (req, res) => {
  const reviews = await Review.find({ dealership: req.params.id }).sort({ time: -1 });
  res.json(reviews);
});

app.post('/insertReview', async (req, res) => {
  const review = new Review(req.body);
  await review.save();
  res.json({ message: 'Review added successfully', review });
});

app.listen(5000, () => console.log('Dealer service running on port 5000'));