let chart;

function skinDetect(){
let f=new FormData();
f.append("image",skinImage.files[0]);
fetch("/skin",{method:"POST",body:f})
.then(r=>r.json()).then(d=>{
skinResult.innerText=`${d.diagnosis} (${d.confidence}%)`;
skinBar.style.width=d.confidence+"%";
});
}

function dosage(){
let f=new FormData();
f.append("geneA",geneA.value);
f.append("geneB",geneB.value);
f.append("weight",weight.value);
fetch("/dosage",{method:"POST",body:f})
.then(r=>r.json()).then(d=>{
doseResult.innerText="دوز: "+d.dose+" mg";
});
}

function ecg(){
let f=new FormData();
f.append("signal",ecgSignal.value);
fetch("/ecg",{method:"POST",body:f})
.then(r=>r.json()).then(d=>{
ecgResult.innerText=`${d.status} (${d.confidence}%)`;
drawChart();
});
}

function drawChart(){
let data=[...Array(100)].map(()=>Math.sin(Math.random()*6));
if(chart)chart.destroy();
chart=new Chart(ecgChart,{
type:"line",
data:{labels:data.map((_,i)=>i),datasets:[{data:data}]},
options:{plugins:{legend:{display:false}}}
});
}
