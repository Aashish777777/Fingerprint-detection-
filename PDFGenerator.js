import { Button } from '@mui/material';
import jsPDF from 'jspdf';
import { motion } from 'framer-motion';

function PDFGenerator({ result }) {
  const generatePDF = () => {
    const doc = new jsPDF();
    doc.setFontSize(20);
    doc.text('Fingerprint Analysis Report', 20, 30);
    let y = 50;
    Object.entries(result).forEach(([key, value]) => {
      doc.setFontSize(12);
      doc.text(`${key}: ${value}`, 20, y);
      y += 20;
    });
    doc.setFontSize(10);
    doc.text('Disclaimer: Hypothetical for education only.', 20, y + 10);
    doc.save('fingerprint_report.pdf');
  };

  return (
    <motion.div whileHover={{ scale: 1.05 }} transition={{ duration: 0.2 }}>
      <Button variant="contained" className="btn-primary" onClick={generatePDF}>
        Download PDF Report
      </Button>
    </motion.div>
  );
}

export default PDFGenerator;