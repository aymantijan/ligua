document.addEventListener('DOMContentLoaded', function() {
    const ctx = document.getElementById('playerRadarChart');

    if (!ctx) {
        console.error('Canvas not found');
        return;
    }

    if (typeof Chart === 'undefined') {
        console.error('Chart.js not loaded');
        return;
    }

    const radarChart = new Chart(ctx, {
        type: 'radar',
        data: window.playerRadarData,
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    display: true,
                    labels: {
                        font: { size: 14, weight: 'bold' },
                        color: '#333',
                        padding: 20
                    }
                }
            },
            scales: {
                r: {
                    beginAtZero: true,
                    max: 100,
                    min: 0,
                    ticks: {
                        stepSize: 20,
                        backdropColor: 'transparent',
                        color: '#999',
                        font: { size: 11 }
                    },
                    grid: {
                        color: 'rgba(200, 200, 200, 0.3)'
                    }
                }
            }
        }
    });
});
