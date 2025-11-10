import { Grid, Card, CardContent, Typography } from '@mui/material';
import { motion } from 'framer-motion';

function ResultsDisplay({ result }) {
  if (!result) return null;

  const items = [
    { title: 'Clarity', value: result.clarity, icon: '👁️' },
    { title: 'Pores', value: result.pores, icon: '🔍' },
    { title: 'Gender', value: result.gender, icon: '👤' },
    { title: 'Disorder Risk', value: result.disorder, icon: '⚠️' },
    { title: 'Blood Group', value: result.blood, icon: '🩸' },
  ];

  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ duration: 0.5 }}>
      <Typography variant="h4" gutterBottom style={{ textAlign: 'center', color: '#1976d2' }}>
        Analysis Results
      </Typography>
      <Grid container spacing={3}>
        {items.map((item, index) => (
          <Grid item xs={12} md={6} key={index}>
            <motion.div whileHover={{ scale: 1.05 }} transition={{ duration: 0.2 }}>
              <Card className="card">
                <CardContent>
                  <Typography variant="h6">{item.icon} {item.title}</Typography>
                  <Typography>{item.value}</Typography>
                </CardContent>
              </Card>
            </motion.div>
          </Grid>
        ))}
      </Grid>
    </motion.div>
  );
}

export default ResultsDisplay;