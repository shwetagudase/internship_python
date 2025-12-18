function changeText(){
    document.getElementById("msg").innerText ="This text is changed";
}

function changecolor(){
    document.getElementById("msg").style.color="Red";
}

function showtext(){
    let name= document.getElementById("name").value;
    document.getElementById("title").innerText="Hello, "+ name;
}