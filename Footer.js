import { Typography, Container, Link } from '@mui/material';
import { motion } from 'framer-motion';

function Footer() {
  return (
    <motion.footer
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      transition={{ duration: 0.5, delay: 0.2 }}
      style={{ textAlign: 'center', padding: '20px', backgroundColor: '#f5f5f5', marginTop: 'auto' }}
    >
      <Container>
        <Typography variant="body2" color="textSecondary">
          Disclaimer: Hypothetical correlations for education only. Not for medical use. Consult professionals.
        </Typography>
        <Typography variant="body2">
          <Link href="/about" color="primary">Learn More</Link> | © 2025 Fingerprint Analyzer
        </Typography>
      </Container>
    </motion.footer>
  );
}

export default Footer;