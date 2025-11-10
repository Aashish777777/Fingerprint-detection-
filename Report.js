import { useState } from 'react';
import { Button, Typography, Container } from '@mui/material';
import axios from 'axios';
import { motion } from 'framer-motion';

function Report() {
  const [result, setResult] = useState(null);

  const fetchLatestResult = () => {
    const history = JSON.parse(localStorage.getItem('analysisHistory') || '[]');
    if (history.length > 0) {
      setResult(history[history.length - 1]);
    } else {
      alert('No recent analysis found.');
    }
  };

  const downloadPDF = async () => {
    if (!result) return;
    try {
      const response = await axios.post(`${process.env.REACT_APP_API_URL}/download_report`, result, { responseType: 'blob' });
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', 'fingerprint_report.pdf');
      document.body.appendChild(link);
      link.click();
    } catch (err) {
      alert('Error downloading PDF: ' + err.message);
    }
  };

  return (
    <Container className="container">
      <motion.div initial={{ y: 50 }} animate={{ y: 0 }} transition={{ duration: 0.5 }}>
        <Typography variant="h3" gutterBottom>Generate Report</Typography>
        <Button variant="contained" className="btn-primary" onClick={fetchLatestResult}>
          Load Latest Analysis
        </Button>
        {result && (
          <Button variant="contained" className="btn-primary" onClick={downloadPDF} style={{ marginLeft: 10 }}>
            Download PDF Report
          </Button>
        )}
      </motion.div>
    </Container>
  );
}

export default Report;