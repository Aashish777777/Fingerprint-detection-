import { AppBar, Toolbar, Button, Typography, IconButton } from '@mui/material';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import FingerprintIcon from '@mui/icons-material/Fingerprint';

function Header() {
  return (
    <motion.div initial={{ y: -50 }} animate={{ y: 0 }} transition={{ duration: 0.5 }}>
      <AppBar position="static" style={{ backgroundColor: '#1976d2' }}>
        <Toolbar>
          <IconButton edge="start" color="inherit" component={Link} to="/">
            <FingerprintIcon />
          </IconButton>
          <Typography variant="h6" style={{ flexGrow: 1 }}>
            🩺 Fingerprint Health Analyzer
          </Typography>
          <motion.div whileHover={{ scale: 1.05 }}>
            <Button color="inherit" component={Link} to="/">Home</Button>
          </motion.div>
          <motion.div whileHover={{ scale: 1.05 }}>
            <Button color="inherit" component={Link} to="/analysis">Analysis</Button>
          </motion.div>
          <motion.div whileHover={{ scale: 1.05 }}>
            <Button color="inherit" component={Link} to="/dashboard">Dashboard</Button>
          </motion.div>
          <motion.div whileHover={{ scale: 1.05 }}>
            <Button color="inherit" component={Link} to="/history">History</Button>
          </motion.div>
          <motion.div whileHover={{ scale: 1.05 }}>
            <Button color="inherit" component={Link} to="/report">Report</Button>
          </motion.div>
          <motion.div whileHover={{ scale: 1.05 }}>
            <Button color="inherit" component={Link} to="/about">About</Button>
          </motion.div>
        </Toolbar>
      </AppBar>
    </motion.div>
  );
}

export default Header;