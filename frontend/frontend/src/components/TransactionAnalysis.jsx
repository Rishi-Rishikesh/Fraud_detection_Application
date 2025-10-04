import { useState } from 'react';
import { Container, Box, Typography } from '@mui/material';
import TransactionForm from './TransactionForm';
import PredictionResult from './PredictionResult';

const TransactionAnalysis = () => {
  const [predictionResult, setPredictionResult] = useState(null);

  const handlePredictionResult = (result) => {
    setPredictionResult(result);
  };

  return (
    <Container maxWidth="lg">
      <Box sx={{ my: 4 }}>
        <Typography
          variant="h4"
          component="h1"
          gutterBottom
          align="center"
          sx={{ mb: 4 }}
        >
          Transaction Analysis
        </Typography>
        <Typography
          variant="h6"
          align="center"
          color="text.secondary"
          paragraph
          sx={{ mb: 4 }}
        >
          Enter transaction details below to analyze for potential fraud
        </Typography>
        
        <TransactionForm onPredictionResult={handlePredictionResult} />
        {predictionResult && <PredictionResult result={predictionResult} />}
      </Box>
    </Container>
  );
};

export default TransactionAnalysis;