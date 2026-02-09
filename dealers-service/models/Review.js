const mongoose = require('mongoose');

const ReviewSchema = new mongoose.Schema({
  user_id: Number,
  name: String,
  dealership: { type: mongoose.Schema.Types.ObjectId, ref: 'Dealer' },
  review: String,
  time: { type: Date, default: Date.now },
  purchase: Boolean,
  purchase_date: Date,
  car_make: String,
  car_model: String,
  car_year: Number
});

module.exports = mongoose.model('Review', ReviewSchema);