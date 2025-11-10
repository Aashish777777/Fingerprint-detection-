import { useState } from 'react';
import { Container, CircularProgress, Box, Typography } from '@mui/material';
import axios from 'axios';
import { motion } from 'framer-motion';
import UploadForm from '../components/UploadForm';
import ResultsDisplay from '../components/ResultsDisplay';
import '../styles/Analysis.css';

function Analysis() {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleUpload = async (file) => {
    console.log('Analyze button clicked, file:', file);  // Debug
    if (!file) {
      alert('Please select a .BMP file first.');
      return;
    }
    const formData = new FormData();
    formData.append('image', file);
    setLoading(true);

    try {
      console.log('API URL:', process.env.REACT_APP_API_URL);  // Debug
      const res = await axios.post(
        `${process.env.REACT_APP_API_URL}/analyze`,
        formData,
        { headers: { 'Content-Type': 'multipart/form-data' } }
      );

      console.log('Analysis result:', res.data);  // Debug
      setResult(res.data);

      // Save to local history
      const history = JSON.parse(localStorage.getItem('analysisHistory') || '[]');
      localStorage.setItem('analysisHistory', JSON.stringify([...history, res.data]));
    } catch (err) {
      console.error('Error:', err);
      alert('Analysis failed: ' + (err.response?.data?.error || err.message));
    } finally {
      setLoading(false);
    }
  };

  return (
    <Container className="container">
      <motion.div
        initial={{ opacity: 0, y: -40 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
      >
        <Typography variant="h3" gutterBottom className="page-title">
          Fingerprint Analysis
        </Typography>

        <UploadForm onUpload={handleUpload} />

        {loading && (
          <Box textAlign="center" mt={4}>
            <CircularProgress />
            <Typography variant="body1" mt={2}>
              Analyzing fingerprint...
            </Typography>
          </Box>
        )}

        {result && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ duration: 0.8 }}
          >
            <ResultsDisplay result={result} />

            <Box textAlign="center" mt={4} className="result-box">
              <Typography variant="h4" gutterBottom>
                🩺 Analysis Results
              </Typography>
              <Typography variant="h6">Clarity: {result.clarity}</Typography>
              <Typography variant="h6">Pores: {result.pores}</Typography>
              <Typography variant="h6">Gender: {result.gender}</Typography>
              <Typography variant="h6">Disorder Risk: {result.disorder}</Typography>
              <Typography variant="h6">Blood Group: {result.blood}</Typography>
            </Box>
          </motion.div>
        )}
      </motion.div>
    </Container>
  );
}

export default Analysis;
