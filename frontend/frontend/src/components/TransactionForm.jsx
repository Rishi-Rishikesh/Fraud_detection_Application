import { useState } from 'react';
import {
  Box,
  TextField,
  Button,
  Card,
  CardContent,
  Typography,
  Grid,
  CircularProgress,
  Alert,
} from '@mui/material';
import axios from 'axios';

const TransactionForm = ({ onPredictionResult }) => {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [formData, setFormData] = useState({
    amount: '',
    oldbalanceOrg: '',
    newbalanceOrig: '',
    oldbalanceDest: '',
    newbalanceDest: '',
    type: '',
  });

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      // Validate input values
      const amount = parseFloat(formData.amount);
      const oldbalanceOrg = parseFloat(formData.oldbalanceOrg);
      const newbalanceOrig = parseFloat(formData.newbalanceOrig);
      const oldbalanceDest = parseFloat(formData.oldbalanceDest);
      const newbalanceDest = parseFloat(formData.newbalanceDest);

      // Basic validation
      if (amount <= 0) {
        throw new Error('Amount must be greater than 0');
      }
      if (oldbalanceOrg < 0 || newbalanceOrig < 0 || oldbalanceDest < 0 || newbalanceDest < 0) {
        throw new Error('Balances cannot be negative');
      }
      if (!formData.type) {
        throw new Error('Transaction type is required');
      }

      const response = await axios.post('http://localhost:8000/predict', {
        amount,
        oldbalanceOrg,
        newbalanceOrig,
        oldbalanceDest,
        newbalanceDest,
        type: formData.type,
      });

      onPredictionResult(response.data);
    } catch (err) {
      setError(err.response?.data?.detail || err.message || 'Error making prediction. Please try again.');
      console.error('Error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <Card elevation={3}>
      <CardContent>
        <Typography variant="h5" gutterBottom>
          Transaction Details
        </Typography>
        <form onSubmit={handleSubmit}>
          <Grid container spacing={3}>
            <Grid item xs={12} sm={6}>
              <TextField
                fullWidth
                label="Amount"
                name="amount"
                type="number"
                value={formData.amount}
                onChange={handleChange}
                required
              />
            </Grid>
            <Grid item xs={12} sm={6}>
              <TextField
                fullWidth
                label="Transaction Type"
                name="type"
                value={formData.type}
                onChange={handleChange}
                required
                select
                SelectProps={{
                  native: true,
                }}
              >
                <option value="">Select type</option>
                <option value="TRANSFER">Transfer</option>
                <option value="CASH_OUT">Cash Out</option>
                <option value="DEBIT">Debit</option>
                <option value="PAYMENT">Payment</option>
              </TextField>
            </Grid>
            <Grid item xs={12} sm={6}>
              <TextField
                fullWidth
                label="Old Balance (Origin)"
                name="oldbalanceOrg"
                type="number"
                value={formData.oldbalanceOrg}
                onChange={handleChange}
                required
              />
            </Grid>
            <Grid item xs={12} sm={6}>
              <TextField
                fullWidth
                label="New Balance (Origin)"
                name="newbalanceOrig"
                type="number"
                value={formData.newbalanceOrig}
                onChange={handleChange}
                required
              />
            </Grid>
            <Grid item xs={12} sm={6}>
              <TextField
                fullWidth
                label="Old Balance (Destination)"
                name="oldbalanceDest"
                type="number"
                value={formData.oldbalanceDest}
                onChange={handleChange}
                required
              />
            </Grid>
            <Grid item xs={12} sm={6}>
              <TextField
                fullWidth
                label="New Balance (Destination)"
                name="newbalanceDest"
                type="number"
                value={formData.newbalanceDest}
                onChange={handleChange}
                required
              />
            </Grid>
            <Grid item xs={12}>
              <Box display="flex" justifyContent="center">
                <Button
                  variant="contained"
                  color="primary"
                  type="submit"
                  disabled={loading}
                  sx={{ minWidth: 200 }}
                >
                  {loading ? <CircularProgress size={24} /> : 'Analyze Transaction'}
                </Button>
              </Box>
            </Grid>
          </Grid>
        </form>
        {error && (
          <Box mt={2}>
            <Alert severity="error">{error}</Alert>
          </Box>
        )}
      </CardContent>
    </Card>
  );
};

export default TransactionForm;