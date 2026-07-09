// ================================
// API URL
// ================================

const API = "http://127.0.0.1:8000/environment";

// Charts
let riskChart;
let areaChart;
let weatherChart;
let roadChart;
let aqiChart;
let trafficChart;
let waterChart;
let pieChart;
let roadDangerChart;


// ================================
// Theme Toggle
// ================================

const themeBtn = document.getElementById("themeBtn");

themeBtn.onclick = () => {

    document.body.classList.toggle("dark");

    if(document.body.classList.contains("dark")){

        themeBtn.innerHTML="☀️";

    }
    else{

        themeBtn.innerHTML="🌙";

    }

};


// ================================
// Refresh
// ================================

function refreshDashboard(){

    loadDashboard();

}

// ================================
// Dashboard Summary
// ================================

async function loadSummary(){

    const response = await fetch(
        API + "/dashboard-summary"
    );

    const data = await response.json();
    console.log(data);

    document.getElementById("tripCount").innerHTML =
        data.total_trips;

    document.getElementById("avgRisk").innerHTML =
        data.average_environment_risk + "%";

    document.getElementById("avgAQI").innerHTML =
        data.average_aqi;

    document.getElementById("waterTrips").innerHTML =
        data.waterlogged_trips;

    document.getElementById("blackspots").innerHTML =
        data.blackspot_trips;

    document.getElementById("temp").innerHTML =
        data.average_temperature + "°C";

}

// ================================
// Live Risk
// ================================

async function loadLiveRisk(){

    const response = await fetch(
        API + "/live-risk"
    );

    const data = await response.json();

    const risk = data.risk_percentage;

    document.getElementById("liveRisk").innerHTML =
        risk.toFixed(1)+"%";

    const circle =
        document.querySelector(".risk-circle");

    const label =
        document.getElementById("riskLevel");


    if(risk<35){

        circle.style.background="#22c55e";

        label.innerHTML="SAFE";

    }

    else if(risk<70){

        circle.style.background="#facc15";

        label.innerHTML="MODERATE";

    }

    else{

        circle.style.background="#ef4444";

        label.innerHTML="HIGH RISK";

    }

}
// ================================
// Risk Distribution
// ================================

async function loadRiskPie(){

    const response = await fetch(
        API+"/risk-distribution"
    );

    const data = await response.json();

    const labels =
        data.map(x=>x.risk_level);

    const values =
        data.map(x=>x.count);

    if(pieChart)
        pieChart.destroy();

    pieChart = new Chart(

        document.getElementById("pieChart"),

        {

            type:"doughnut",

            data:{

                labels:labels,

                datasets:[{

                    data:values

                }]

            },

            options:{

                responsive:true,

                plugins:{

                    legend:{

                        position:"bottom"

                    }

                }

            }

        }

    );

}

// ================================
// Weather
// ================================

async function loadWeather(){

    const response =
        await fetch(
            API+"/weather-analysis"
        );

    const data =
        await response.json();

    if(weatherChart)
        weatherChart.destroy();

    weatherChart =
        new Chart(

            document.getElementById("weatherChart"),

            {

                type:"bar",

                data:{

                    labels:data.map(x=>x.weather),

                    datasets:[{

                        label:"Trips",

                        data:data.map(x=>x.count)

                    }]

                },

                options:{

                    responsive:true

                }

            }

        );

}
// ================================
// Top Dangerous Areas
// ================================

async function loadAreas(){

    const response =
        await fetch(API+"/high-risk-areas");

    const data =
        await response.json();

    if(areaChart)
        areaChart.destroy();

    areaChart =
        new Chart(

            document.getElementById("areaChart"),

            {

                type:"bar",

                data:{

                    labels:data.map(x=>x.area),

                    datasets:[{

                        label:"Average Risk",

                        data:data.map(
                            x=>x.environment_risk_percentage ??
                               x.average_risk
                        )

                    }]

                }

            }

        );

}
// ================================
// AQI
// ================================

async function loadAQI(){

    const response =
        await fetch(API+"/aqi");

    const data =
        await response.json();

    if(aqiChart)
        aqiChart.destroy();

    aqiChart =
        new Chart(

            document.getElementById("aqiChart"),

            {

                type:"line",

                data:{

                    labels:data.map(x=>x.area),

                    datasets:[{

                        label:"AQI",

                        data:data.map(
                            x=>x.average_aqi ?? x.aqi
                        ),

                        tension:.4

                    }]

                }

            }

        );

}
// ================================
// Road Quality
// ================================

async function loadRoad(){

    const response =
        await fetch(API+"/road-quality");

    const data =
        await response.json();

    if(roadChart)
        roadChart.destroy();

    roadChart =
        new Chart(

            document.getElementById("roadChart"),

            {

                type:"pie",

                data:{

                    labels:data.map(x=>x.road_quality),

                    datasets:[{

                        data:data.map(x=>x.count)

                    }]

                }

            }

        );

}
// ================================
// Traffic
// ================================

async function loadTraffic(){

    const response =
        await fetch(API+"/traffic");

    const data =
        await response.json();

    if(trafficChart)
        trafficChart.destroy();

    trafficChart =
        new Chart(

            document.getElementById("trafficChart"),

            {

                type:"bar",

                data:{

                    labels:data.map(
                        x=>x.traffic_level
                    ),

                    datasets:[{

                        label:"Trips",

                        data:data.map(x=>x.count)

                    }]

                }

            }

        );

}
// ================================
// Waterlogging
// ================================

async function loadWater(){

    const response =
        await fetch(API+"/waterlogging");

    const data =
        await response.json();

    if(waterChart)
        waterChart.destroy();

    waterChart =
        new Chart(

            document.getElementById("waterChart"),

            {

                type:"bar",

                data:{

                    labels:data.map(x=>x.area),

                    datasets:[{

                        label:"Trips",

                        data:data.map(
                            x=>x.waterlogged_trips
                        )

                    }]

                }

            }

        );

}
// ================================
// Dangerous Roads
// ================================

async function loadDangerRoads(){

    const response =
        await fetch(
            API+"/dangerous-roads"
        );

    const data =
        await response.json();

    if(roadDangerChart)
        roadDangerChart.destroy();

    roadDangerChart =
        new Chart(

            document.getElementById("roadDangerChart"),

            {

                type:"bar",

                data:{

                    labels:data.map(
                        x=>x.road_name
                    ),

                    datasets:[{

                        label:"Average Risk",

                        data:data.map(
                            x=>x.environment_risk_percentage ??
                               x.average_risk
                        )

                    }]

                }

            }

        );

}
// ================================
// Risk Trend
// ================================

async function loadRiskTrend(){

    const response =
        await fetch(API+"/all");

    const data =
        await response.json();

    const sample =
        data.slice(0,50);

    if(riskChart)
        riskChart.destroy();

    riskChart =
        new Chart(

            document.getElementById("riskChart"),

            {

                type:"line",

                data:{

                    labels:sample.map(
                        x=>x.trip_id
                    ),

                    datasets:[{

                        label:"Risk",

                        data:sample.map(
                            x=>x.environment_risk_percentage
                        ),

                        tension:.4

                    }]

                }

            }

        );

}
// ================================
// Load Dashboard
// ================================

async function loadDashboard(){

    await loadSummary();

    await loadLiveRisk();

    await loadRiskPie();

    await loadWeather();

    await loadAreas();

    await loadAQI();

    await loadRoad();

    await loadTraffic();

    await loadWater();

    await loadDangerRoads();

    await loadRiskTrend();

}
// ================================
// Initial Load
// ================================

loadDashboard();


// Refresh every 30 seconds 

setInterval(

    loadDashboard,

    30000

);