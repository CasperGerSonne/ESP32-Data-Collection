let chart = null;

async function fetchData() {
    const fileSelect = document.getElementById("fileselect");
    const selectedFile = fileSelect.value;

    if (!selectedFile) return;   // VERY IMPORTANT

    try {
        const response = await fetch(`/getData?file=${encodeURIComponent(selectedFile)}`);
        const information = await response.json();

        if (!information.labels || !information.temperatures || !information.humidity) {
            console.log("No chart data returned");
            return;
        }

        updateChart(information.labels, information.temperatures, information.humidity);

    } catch (error) {
        console.error("Error fetching data:", error);
    }
}

function updateChart(labels, temperatures, humidity) {

    const ctx = document.getElementById('DataChart').getContext('2d');

    if (Math.max(...labels) > 60){
        labels = labels.map(label => label / 60);
        timeunit = 'Minutes';
    }
    if (chart === null) {
    // Create chart first time
    chart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [
                {
                    label: 'Temperature C',       // First line
                    data: temperatures,
                    borderColor: 'red',        // Line color
                    borderWidth: 2,
                    fill: false,
                    tension: 0.2
                },
                {
                    label: 'Humidity %',          // Second line
                    data: humidity,             // Make sure you pass this array from fetchData
                    borderColor: 'blue',       // Line color
                    borderWidth: 2,
                    fill: false,
                    tension: 0.2
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: true,             // Show legend
                    position: 'top'            // Position can be 'top', 'bottom', 'left', 'right'
                },
                tooltip: {
                    enabled: true
                }
            },
            scales: {
                 x: {
                    title: {
                        display: true,
                        text: 'Seconds',  // ✅ This is your x-axis label
                        font: {
                            size: 16,
                            weight: 'bold'
                        }
                    }
                },
                y: {
                    beginAtZero: true
                }
            }
        }
    });

    } else {
        // Update existing chart
        chart.data.labels = labels;
        chart.data.datasets[0].data = temperatures;
        chart.data.datasets[0].label = 'Temperature C';

        chart.data.datasets[1].data = humidity;
        chart.data.datasets[1].label = 'Humidity %';

        chart.update();
    }
}

// Auto refresh every 2 seconds
setInterval(fetchData, 2000);

// Load once when page opens
window.onload = fetchData;
