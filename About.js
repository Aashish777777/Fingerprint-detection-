import { Typography, Container, Card, CardContent } from '@mui/material';
import { motion } from 'framer-motion';

function About() {
  return (
    <Container className="container">
      <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ duration: 0.5 }}>
        <Typography variant="h3" gutterBottom>About</Typography>
        <Card className="card">
          <CardContent>
            <Typography variant="h6">What is this app?</Typography>
            <Typography variant="body1" paragraph>
              This AI-powered tool analyzes fingerprint images to provide hypothetical correlations for medical insights, such as stress levels, gender prediction, and blood groups. It's for educational purposes only.
            </Typography>
            <Typography variant="h6">How it works</Typography>
            <Typography variant="body1" paragraph>
              Upload a .BMP fingerprint image. Our ML models extract features and predict based on patterns. Results are not diagnostic—consult professionals.
            </Typography>
            <Typography variant="h6">Disclaimer</Typography>
            <Typography variant="body2" style={{ color: 'red' }}>
              Not for medical use. Hypothetical only. We are not liable for any decisions based on this app.
            </Typography>
          </CardContent>
        </Card>
      </motion.div>
    </Container>
  );
}

export default About;