from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
<!DOCTYPE html>
<html>
<head>
<title>Robotics Lab</title>

<style>

body{
    font-family:Arial;
    background:#eef5ff;
    text-align:center;
    margin:0;
}

header{
    background:#1565c0;
    color:white;
    padding:20px;
}

button{
    padding:12px 25px;
    background:#1565c0;
    color:white;
    border:none;
    border-radius:5px;
    cursor:pointer;
    font-size:16px;
}

button:hover{
    background:#0d47a1;
}

#dashboard{
    display:none;
    margin-top:30px;
}

.card{
    display:inline-block;
    width:220px;
    margin:15px;
    padding:20px;
    background:white;
    border-radius:10px;
    box-shadow:0 4px 10px gray;
}

.card h3{
    color:#1565c0;
}

</style>

</head>

<body>

<header>

<h1>🤖 Robotics Lab Management System</h1>

<p>Welcome to Robotics Lab</p>

</header>

<div id="home">

<br>

<button onclick="enterLab()">Enter Lab</button>

</div>

<div id="dashboard">

<h2>Robotics Lab Dashboard</h2>

<div class="card">
<h3>Lab Status</h3>
<p style="color:green;"><b>OPEN</b></p>
</div>

<div class="card">
<h3>Today's Experiment</h3>
<p>Robot Navigation</p>
</div>

<div class="card">
<h3>Instructor</h3>
<p>Mahesh Lokande</p>
</div>

<div class="card">
<h3>Available Robots</h3>
<p>8 Robots</p>
</div>

<div class="card">
<h3>Lab Timing</h3>
<p>9:00 AM - 5:00 PM</p>
</div>

<div class="card">
<h3>Safety</h3>
<p>Wear Safety Kit</p>
</div>

</div>

<script>

function enterLab(){

document.getElementById("home").style.display="none";

document.getElementById("dashboard").style.display="block";

}

</script>

</body>
</html>
""")

if __name__ == "__main__":
    app.run(debug=True)