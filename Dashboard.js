import { Typography, Container } from '@mui/material';
import { Bar } from 'react-chartjs-2';
import { motion } from 'framer-motion';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';

// ✅ Register Chart.js components (required in v3+)
ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend);

function Dashboard() {
  const data = {
    labels: ['Clarity', 'Pores', 'Gender', 'Disorder', 'Blood Group'],
    datasets: [
      {
        label: 'Accuracy (%)',
        data: [85, 90, 80, 75, 88],
        backgroundColor: '#1976d2',
      },
    ],
  };

  const options = {
    responsive: true,
    plugins: {
      legend: { position: 'top' },
      title: { display: true, text: 'Fingerprint Analysis Accuracy Dashboard' },
    },
    scales: {
      y: {
        beginAtZero: true,
        max: 100,
        title: { display: true, text: 'Accuracy (%)' },
      },
      x: {
        title: { display: true, text: 'Models' },
      },
    },
  };

  return (
    <Container className="container" style={{ marginTop: '50px' }}>
      <motion.div
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
      >
        <Typography variant="h3" gutterBottom>
          Dashboard
        </Typography>
        <Bar data={data} options={options} />
      </motion.div>
    </Container>
  );
}

export default Dashboard;
