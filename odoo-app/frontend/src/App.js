import React, { useState, useEffect } from 'react';

function App() {
  const [projects, setProjects] = useState([]);
  const [error, setError] = useState(null);

  useEffect(() => {
    // Usamos /api/monitored-projects, que será redirigido por el proxy de Nginx
    // al servicio de backend en el entorno de Cloud Run.
    fetch('/api/monitored-projects')
      .then(response => {
        if (!response.ok) {
          throw new Error('Network response was not ok');
        }
        return response.json();
      })
      .then(data => setProjects(data))
      .catch(error => {
        console.error("Error fetching data: ", error);
        setError("No se pudo cargar la información. Asegúrate de que el servicio de backend esté funcionando y sea accesible.");
      });
  }, []);

  const ProgressBar = ({ cost, budget }) => {
    const percentage = budget > 0 ? (cost / budget) * 100 : 0;
    let color = '#4285f4'; // Google Blue
    if (percentage > 90) {
      color = '#d93025'; // Google Red
    } else if (percentage > 75) {
      color = '#f9ab00'; // Google Yellow
    }
  
    return (
      <div className="progress-bar">
        <div className="progress" style={{ width: `${Math.min(percentage, 100)}%`, backgroundColor: color }}></div>
      </div>
    );
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>Dashboard de Monitorización de Proyectos GCP</h1>
      </header>
      
      {error && <p style={{ color: 'red' }}>{error}</p>}

      <div className="dashboard">
        {projects.map(project => (
          <div key={project.projectId} className="project-card">
            <h2>{project.projectName}</h2>
            <p><strong>ID:</strong> {project.projectId}</p>
            <p><strong>Costo Actual:</strong> {project.cost.toFixed(2)} {project.currency}</p>
            <p><strong>Presupuesto:</strong> {project.budget.toFixed(2)} {project.currency}</p>
            <ProgressBar cost={project.cost} budget={project.budget} />
          </div>
        ))}
      </div>
    </div>
  );
}

export default App;
