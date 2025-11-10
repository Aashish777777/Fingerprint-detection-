import { useState, useEffect } from 'react';
import { Typography, Container, Accordion, AccordionSummary, AccordionDetails } from '@mui/material';
import ExpandMoreIcon from '@mui/icons-material/ExpandMore';
import { motion } from 'framer-motion';

function History() {
  const [history, setHistory] = useState([]);

  useEffect(() => {
    const stored = JSON.parse(localStorage.getItem('analysisHistory') || '[]');
    setHistory(stored);
  }, []);

  return (
    <Container className="container">
      <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ duration: 0.5 }}>
        <Typography variant="h3" gutterBottom>Analysis History</Typography>
        {history.length === 0 ? (
          <Typography>No analyses yet.</Typography>
        ) : (
          history.map((item, index) => (
            <Accordion key={index}>
              <AccordionSummary expandIcon={<ExpandMoreIcon />}>
                <Typography>Analysis {index + 1}</Typography>
              </AccordionSummary>
              <AccordionDetails>
                <Typography>Clarity: {item.clarity}</Typography>
                <Typography>Pores: {item.pores}</Typography>
                <Typography>Gender: {item.gender}</Typography>
                <Typography>Disorder: {item.disorder}</Typography>
                <Typography>Blood Group: {item.blood}</Typography>
              </AccordionDetails>
            </Accordion>
          ))
        )}
      </motion.div>
    </Container>
  );
}

export default History;