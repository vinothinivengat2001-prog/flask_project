function validateForm(){

let username = document.getElementById("username").value
let password = document.getElementById("password").value
let alert= document.getElementById("alert")

if(username=="" || password==""){
alert.innerText="Please fill all fields"
return false
}

if(password.length < 4){
alert.innerText="Password must be at least 4 characters"
return false
}

return true
}
