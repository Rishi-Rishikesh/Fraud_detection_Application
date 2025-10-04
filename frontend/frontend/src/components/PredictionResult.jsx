import { Box, Paper, Typography } from '@mui/material';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend } from 'recharts';

const PredictionResult = ({ result }) => {
  if (!result) return null;

  const data = [
    {
      name: 'Prediction Probability',
      Fraudulent: result.fraud_probability * 100,
      Legitimate: (1 - result.fraud_probability) * 100,
    },
  ];

  const getPredictionColor = (probability) => {
    if (probability > 0.7) return '#d32f2f';
    if (probability > 0.3) return '#f57c00';
    return '#2e7d32';
  };

  return (
    <Paper elevation={3} sx={{ p: 3, mt: 3 }}>
      <Typography variant="h5" gutterBottom>
        Analysis Result
      </Typography>
      <Box sx={{ mt: 2 }}>
        <Typography
          variant="h6"
          sx={{
            color: getPredictionColor(result.fraud_probability),
            fontWeight: 'bold',
          }}
        >
          {result.fraud_probability > 0.5
            ? 'Potential Fraud Detected'
            : 'Transaction Appears Legitimate'}
        </Typography>
        <Typography variant="body1" sx={{ mt: 1 }}>
          Fraud Probability: {(result.fraud_probability * 100).toFixed(2)}%
        </Typography>
      </Box>
      <Box sx={{ mt: 3, overflowX: 'auto' }}>
        <BarChart width={600} height={300} data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="name" />
          <YAxis />
          <Tooltip />
          <Legend />
          <Bar
            dataKey="Fraudulent"
            fill="#d32f2f"
            name="Fraud Probability"
          />
          <Bar
            dataKey="Legitimate"
            fill="#2e7d32"
            name="Legitimate Probability"
          />
        </BarChart>
      </Box>
    </Paper>
  );
};

export default PredictionResult;