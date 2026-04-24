import React, { useState } from "react";
import axios from "axios";
import {
  Box,
  Button,
  TextField,
  Grid,
  Card,
  CardContent,
  Typography,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  Modal,
} from "@mui/material";

export default function App() {

  const flattenObject = (obj, prefix = "") => {
    let result = {};
    for (let key in obj) {
      const value = obj[key];
      const newKey = prefix ? `${prefix}.${key}` : key;

      if (typeof value === "object" && value !== null && !Array.isArray(value)) {
        Object.assign(result, flattenObject(value, newKey));
      } else {
        result[newKey] = value;
      }
    }
    return result;
  };
  const [lat, setLat] = useState(0);
  const [lon, setLon] = useState(0);
  const [radius, setRadius] = useState(0);
  const [polygonInput, setPolygonInput] = useState("[]");

  const [tableData, setTableData] = useState([]);
  const [savedRecord, setSavedRecord] = useState(null);

  const [open, setOpen] = useState(false);

  const handleOpen = () => setOpen(true);
  const handleClose = () => setOpen(false);

  const [fullData, setFullData] = useState({
    type: "",
    subtype: "",
    status: "",
    project_id: "",
    region: "",
    coordinates: { lat: 0, lon: 0 },
    date: "2026-04-24",
    timestamp: new Date().toISOString(),
    operator_id: "",
    priority: "",
    source: "",
    quality_score: 0,
    metadata: {},
    metrics: {},
  });

  const backendUrl = `http://${process.env.REACT_APP_BACKEND_HOST}:${process.env.REACT_APP_BACKEND_PORT}/api/v1`;

  const callApi = async (endpoint, payload = {}) => {
    try {
      const res = await axios.get(`${backendUrl}/${endpoint}`, { params: payload });

      if (res.data && res.data.data) {
        Array.isArray(res.data.data) ? setTableData(res.data.data): setTableData([res.data.data]);
      } else {
        setTableData([]);
      }
    } catch (err) {
      console.error(err);
    }
  };

  const callApiPolygon = async (endpoint, payload = {}) => {
    try {
      const res = await axios.post(`${backendUrl}/${endpoint}`, payload);

      if (res.data && res.data.data) {
        Array.isArray(res.data.data) ? setTableData(res.data.data): setTableData([res.data.data]);
      } else {
        setTableData([]);
      }
    } catch (err) {
      console.error(err);
    }
  };

  const saveRecord = async () => {
    handleOpen();
    console.log("Datos a enviar:", fullData);
    /*try {
      const res = await axios.post(`${backendUrl}/interventions`, fullData);
      setSavedRecord(res.data);
    } catch (err) {
      console.error(err);
    }*/
  };

  return (
    <Box p={3}>
      <Typography variant="h4" mb={2}>Consultas y Registro</Typography>

      <div>
        <Button variant="contained" onClick={handleOpen}>
          Abrir modal
        </Button>

        <Modal open={open} onClose={handleClose}>
          <Box
            sx={{
              position: "absolute",
              top: "50%",
              left: "50%",
              transform: "translate(-50%, -50%)",
              bgcolor: "background.paper",
              boxShadow: 24,
              p: 4,
              borderRadius: 2,
              width: 400,
            }}
          >
            <h2>Segmento en construcción</h2>
            <p>Dicho segmento se encuentra en construcción, favor de revisar el console.log para visualizar la data a mandar</p>

            <Button variant="contained" onClick={handleClose}>
              Cerrar
            </Button>
          </Box>
        </Modal>
      </div>

      <Card sx={{ mt: 4 }}>
        <CardContent>
          <Typography variant="h6">Registrar Datos</Typography>
          <Grid container spacing={2}>
            {Object.keys(fullData).map((key) => (
              key !== "coordinates" && key !== "metadata" && key !== "metrics" ? (
                <Grid item xs={12} md={6} key={key}>
                  <TextField
                    label={key}
                    fullWidth
                    value={fullData[key]}
                    onChange={(e) => setFullData({ ...fullData, [key]: e.target.value })}
                  />
                </Grid>
              ) : null
            ))}
          </Grid>
          <Button variant="contained" fullWidth sx={{ mt: 2 }} onClick={saveRecord}>Guardar</Button>
        </CardContent>
      </Card>

      {savedRecord && (
        <Box mt={4}>
          <Typography variant="h5">Registro Guardado</Typography>
          <pre>{JSON.stringify(savedRecord, null, 2)}</pre>
        </Box>
      )}

      <Grid container spacing={2}>
        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Typography variant="h6">Todos los registros</Typography>
              <Button fullWidth variant="contained" onClick={() => callApi("interventions/")}>Consultar</Button>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Typography variant="h6">Lat / Lon</Typography>
              <TextField label="Lat" fullWidth value={lat} onChange={e => setLat(Number(e.target.value))} />
              <TextField label="Lon" fullWidth sx={{ mt: 1 }} value={lon} onChange={e => setLon(Number(e.target.value))} />
              <Button fullWidth variant="contained" sx={{ mt: 1 }} onClick={() => callApi("interventions/nearest", { lat, lon })}>Enviar</Button>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Typography variant="h6">Lat / Lon / Radius</Typography>
              <TextField label="Lat" fullWidth value={lat} onChange={e => setLat(Number(e.target.value))} />
              <TextField label="Lon" fullWidth sx={{ mt: 1 }} value={lon} onChange={e => setLon(Number(e.target.value))} />
              <TextField label="Radius" fullWidth sx={{ mt: 1 }} value={radius} onChange={e => setRadius(Number(e.target.value))} />
              <Button fullWidth variant="contained" sx={{ mt: 1 }} onClick={() => callApi("interventions/within_radius", { lat, lon, radius })}>Enviar</Button>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Typography variant="h6">Polígono</Typography>
              <TextField label="Coordenadas JSON" fullWidth multiline rows={4} value={polygonInput} onChange={e => setPolygonInput(e.target.value)} />
              <Button fullWidth variant="contained" sx={{ mt: 1 }} onClick={() => callApiPolygon("interventions/within_polygon", JSON.parse(polygonInput))}>Enviar</Button>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      <Box mt={4}>
        <Typography variant="h5" mb={2}>Resultados</Typography>
        <TableContainer component={Paper}>
          <Table>
            <TableHead>
              <TableRow>
                {tableData.length > 0 && Object.keys(flattenObject(tableData[0])).map((key) => (
                  <TableCell key={key}>{key}</TableCell>
                ))}
              </TableRow>
            </TableHead>
            <TableBody>
              {tableData.map((row, i) => (
                <TableRow key={i}>
                  {Object.values(flattenObject(row)).map((val, j) => (
                    <TableCell key={j}>{String(val)}</TableCell>
                  ))}
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </TableContainer>
      </Box>
    </Box>
  );
}
