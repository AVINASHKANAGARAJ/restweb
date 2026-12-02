# Ex.05 Complex Problem: Restaurant Website
## Date:02-12-2026

## AIM:
To develop a static Restaurant website to display the food items and services provided by them.

## DESIGN STEPS:

### Step 1:
Requirement collection.

### Step 2:
Creating the layout using HTML and CSS.

### Step 3:
Updating the sample content.

### Step 4:
Choose the appropriate style and color scheme.

### Step 5:
Validate the layout in various browsers.

### Step 6:
Validate the HTML code.

### Step 7:
Publish the website in Localhost.

## PROGRAM:
```
home.html
<html>
      
    <head>
        <link href="home.css" rel="stylesheet">
    </head>
    <body>
       <div class="header">
        <a href="home.html">HOME</a>
        <a href="menu.html">MENU</a>
        <a href="administration.html">ADMINISTRATION</a>
        <a href="contact.html">CONTACT US</a>
       </div>
       <h1>CAPPUCCINO ASSASSINO</h1>
       <h2>"WAKE YOUR SENSES"</h2>
       <p align="center"> "A Flavor That Stays With You"</p>
     <div class="AVINASH">
       <img src="images/download (2).jpg">
       <img src="images/download (1).jpg">
     </div>
     <footer>
       © K AVINASH(26018386)
   </footer>
    </body>
</html>

home.css
body{
    background-color: rgb(189, 136, 61);
    background-image: url("images/cafepic.jpg");
    background-size: 1920px 1080px;
    


h1{
   color:rgb(196, 177, 156);
   font-style:italic;
   font-size: 90px;
   margin-top:70px;
   margin-left:20px;
   font-weight:790;
   margin-bottom:0px;
}

.header{
    background-color:rgb(142, 168, 168);
    position:fixed;
    top:10px;
    right:0;
    width: 390px;
    text-align:center;
    justify-content:space-around;
    display:flex;
    padding:10px;
}
h2{
    font-style:arial;
    color:rgb(148, 170, 170);
    font-weight:40px;
    font-size:20px;
    margin-top:0px;
    right:90px;
    margin-left:20px;
}
p{
    font-style:italic;
    font-size:small;
    color:rgb(16, 14, 12);
    font-weight:90px;
    font-size:50px;
}
.AVINASH{
    justify-content:center;
    display:flex;
    align-items:center;
    gap:70px;

}
.AVINASH img{
    width:300px;
    height:200px;
}
footer{
    color:white;
    padding:10px;
    justify-content:center;
    display:flex;
    background-color:rgb(82, 56, 41);
    position:fixed;
    bottom:0;
    right:0;
    left:0;
}
}
menu.html
<html>
    <head>
        <link href="menu.css" rel="stylesheet">
    </head>
    <body>
        <div class="header">
        <a href="home.html">HOME</a>
        <a href="menu.html">MENU</a>
        <a href="administration.html">ADMINISTRATION</a>
        <a href="contact.html">CONTACT US</a>
       </div>
        <h1>MENU</h1>
        <div class="AVINASH1">
            <div class="menu">
            <img src="images/chocolate milkshake recipe.jpg">
            <h1> MILKSHAKE</h1>
            <p>120 RS</p>
            </div>
            <div class="menu">
            <img src="images/download (4).jpg">
            <h1>MUFFIN</h1>
            <p>60 RS</p>  
            </div>
            <div class="menu">
                <img src="images/download (3).jpg">
                <h1>TEA</h1>
                <p>30 RS</p>

            </div>
            <div class="menu">
                <img src="images/Easy Dosa Recipe with Rice Flour - Madhu's Everyday Indian.jpg">
                <h1>DOSA</h1>
                <p>60 RS</p>
            </div>
           
        </div>
         <footer>
       © K AVINASH (26018386)
</footer>
    </body>
</html>
menu.css
body{
    background-image:url("images/cafepic.jpg");
    background-color:rgb(68, 37, 9);

h1{
    color:rgb(237, 130, 7);
   font-style:italic;
   font-size: 90px;
   margin-top:70px;
   margin-left:27px;
   font-weight:790;
   margin-bottom:0px;
}    
}
.header{
    background-color:rgb(142, 168, 168);
    position:fixed;
    top:10px;
    right:0;
    width: 390px;
    text-align:center;
    justify-content:space-around;
    display:flex;
    padding:10px;
}
.AVINASH1{
    display:flex;
    justify-content:center;
    align-items:center;
    gap:20px;
    flex-wrap:wrap;
    
    
}
.menu{
    display:flex;
    justify-content:center;
    text-align:center;
    background-color:rgb(255, 174, 75);
    border-radius:10px;
    gap:18px;
    padding:70px;
    width:190px;
    flex-direction:column;
    
  
h1{
    font-style:italic;
    font-size:medium;
    text-align:center;
    color:rgb(22, 20, 20)
}    



}
.menu img{
    width:190px;
    height:190px;
    border-radius:8px;
    justify-content:center;
}
footer{
    color:white;
    padding:10px;
    justify-content:center;
    display:flex;
    background-color:rgb(82, 56, 41);
    position:fixed;
    bottom:0;
    right:0;
    left:0;
}
administration.html
<html>
    <head>
        <link href="administration.css" rel="stylesheet">
    </head>
    <body>
        <div class="header">
        <a href="home.html">HOME</a>
        <a href="menu.html">MENU</a>
        <a href="administration.html">ADMINISTRATION</a>
        <a href="contact.html">CONTACT US</a>
       </div>
       <h1>ADMINISTRATION</h1>
       <div class="admin">
          <div class="people">
            <img src="images/WhatsApp Image 2026-11-28 at 7.36.15 PM.jpeg">
            <h1> K AVINASH</h1>
            <p>CEO</p>
          </div>
          <div class="people">
            <img src="images/pavazha malli song launch.jpg">
            <h1> SAI ABHYANKAR</h1>
            <p> MANAGER</p>
          </div>
          <div class="people">
            <img src="D:\capuccino assassino\images\rutu.jpg">
            <h1>RUTU</h1>
            <p>BARISTA</p>  
          </div>
          <div class="people">
            <img src="images/sadie sink for jimmy fallon 2026.jpg">
            <h1>SADIE</h1>
            <p>BAKER</p>
          </div>




       </div>
       <footer>
       © K AVINASH (26018386)
</footer>
    </body>
</html>
administration.css
body{
    background-image:url("images/cafepic.jpg");
    background-color:rgb(224, 143, 3);
h1{
    font-style:italic;
    font-weight:790;
    font-size:90px;
    margin-top:40px;
    margin-left:0px;
    color:rgb(104, 91, 76);
}    
}
.header{
    background-color:rgb(42, 67, 67);
    position:fixed;
    top:10px;
    right:0;
    width: 390px;
    text-align:center;
    justify-content:space-around;
    display:flex;
    padding:10px;
}
.admin{
    justify-content:center;
    align-items:center;
    gap:20px;
    display:flex;
    flex-wrap:wrap;
    margin-top:100px;
}
.people{
    display:flex;
    text-align:center;
    align-items:center;
    height:390px;
    background-color:rgb(170, 108, 32);
    gap:20px;
    padding:20px;
    width:190px;
    flex-direction:column;
    border-radius:8px;
 
h1{
    
    font-style:italic;
    font-size:larger;
    text-align:center;
    color:black
   
}    
}
.people img{
    height:200px;
    width: 200px;
    justify-content:center;
    border-radius:8px;
    align-items:center;
    justify-content:center;
    object-fit:cover;
    object-position:top;
}
footer{
    color:white;
    padding:10px;
    justify-content:center;
    display:flex;
    background-color:rgb(82, 56, 41);
    position:fixed;
    bottom:0;
    right:0;
    left:0;
}
contact.html
<html>
    <head>
        <link href="contact.css" rel="stylesheet">
        </head>
        <body>
             <div class="header">
        <a href="home.html">HOME</a>
        <a href="menu.html">MENU</a>
        <a href="administration.html">ADMINISTRATION</a>
        <a href="contact.html">CONTACT US</a>
       </div>
            <h1>CONTACT US</h1>
            <BR>
            <BR>
        <div class="AVINASH2">

          <h1>VISIT US @:
            </h1>
            <BR>
            <P>111 XYZ STREET ,POES GARDEN-600022</P>
            <h1>PHONE:</h1>
            <BR>
            <P>7896543210</P>
            <h1>EMAIL:
            </h1>
            <BR>
            <P>XYZ@GMAIL.COM</P>
        </div>    
             <footer>
       © K AVINASH (26018386)
</footer>
        </body>
</html>
contact.css
body{
    background-image:url("images/cafepic.jpg");


    background-color:rgb(59, 47, 21);
    h1{
        font-style:italic;
        font-weight:790;
    font-size:90px;
    margin-top:48px;
    margin-left:0px;
    color:rgb(223, 197, 166);
    }
}
.header{
    background-color:rgb(34, 57, 57);
    position:fixed;
    top:10px;
    right:0;
    width: 390px;
    text-align:center;
    justify-content:space-around;
    display:flex;
    padding:10px;
}
.AVINASH2{
    h1{
        color:rgb(18, 18, 17);
        font-size:larger;
        font-size:50px;
    }
    p{
        color:rgb(16, 18, 18);
        font-size:medium;
        font-size:30px;
    }
}
footer{
    color:white;
    padding:10px;
    justify-content:center;
    display:flex;
    background-color:rgb(82, 56, 41);
    position:fixed;
    bottom:0;
    right:0;
    left:0;
}
```

## OUTPUT:
![alt text](<Screenshot (97).png>)
![alt text](<Screenshot (96).png>)
![alt text](<Screenshot (95).png>)
![alt text](<Screenshot (94).png>)
![alt text](<Screenshot (93).png>)
## RESULT:
The program for designing software company website using HTML and CSS is completed successfully.
