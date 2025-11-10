import { useState } from 'react';
import { Button, Typography } from '@mui/material';
import { motion } from 'framer-motion';
import CloudUploadIcon from '@mui/icons-material/CloudUpload';

function UploadForm({ onUpload }) {
  const [file, setFile] = useState(null);

  const handleDrop = (e) => {
    e.preventDefault();
    const droppedFile = e.dataTransfer.files[0];
    if (droppedFile && droppedFile.name.toLowerCase().endsWith('.bmp')) {
      setFile(droppedFile);
    } else {
      alert('Please upload a valid .BMP fingerprint image');
    }
  };

  const handleFileSelect = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile && selectedFile.name.toLowerCase().endsWith('.bmp')) {
      setFile(selectedFile);
    } else {
      alert('Only .BMP files are supported.');
    }
  };

  const handleSubmit = () => {
    if (file) onUpload(file);
    else alert('Please select a fingerprint image first.');
  };

  return (
    <motion.div
      initial={{ scale: 0.9, opacity: 0 }}
      animate={{ scale: 1, opacity: 1 }}
      transition={{ duration: 0.4 }}
      className="card"
      onDrop={handleDrop}
      onDragOver={(e) => e.preventDefault()}
      style={{
        textAlign: 'center',
        padding: '40px',
        border: '2px dashed #1976d2',
        borderRadius: '16px',
        marginBottom: '30px',
      }}
    >
      <CloudUploadIcon style={{ fontSize: 60, color: '#1976d2', marginBottom: 10 }} />
      <Typography variant="h6" gutterBottom>
        Drag & Drop or Select a .BMP Fingerprint Image
      </Typography>

      <input
        type="file"
        accept=".bmp"
        onChange={handleFileSelect}
        style={{ margin: '20px 0' }}
      />

      {file && (
        <Typography variant="body1" style={{ marginBottom: 10 }}>
          Selected: {file.name}
        </Typography>
      )}

      <Button
        variant="contained"
        color="primary"
        className="btn-primary"
        onClick={handleSubmit}
        disabled={!file}
      >
        Analyze
      </Button>
    </motion.div>
  );
}

export default UploadForm;
