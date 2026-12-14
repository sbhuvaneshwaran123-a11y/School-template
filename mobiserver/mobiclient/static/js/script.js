let menuIcon = document.getElementById("micon");
let Menus = document.getElementById("menuItem");

menuIcon.addEventListener("click",()=>{
    // Menus.classList.add("open")
    // Menus.classList.remove("open")
    Menus.classList.toggle("open")
    if(Menus.classList.contains("open")){
        menuIcon.classList.add("bi-x-lg")
        menuIcon.classList.remove("bi-list")
    }
    else{
        menuIcon.classList.add("bi-list")
         menuIcon.classList.remove("bi-x-lg")

    }

})


// let myFormData = document.getElementById("myForm");
// myFormData.addEventListener("submit",(userData) =>{
//    userData.preventDefault();



//     let userName = document.getElementById("clientname").value.trim();
//     let userMobile = document.getElementById("clientmobile").value.trim();
//     let userEmail = document.getElementById("clientemail").value.trim();
//     let userMessages = document.getElementById("cmessages").value.trim();
    


//     let isvalid = true;
//     let Errname = document.getElementById("nameErr");
//     let Errmobile = document.getElementById("mobileErr");
//     let Erremail = document.getElementById("emailErr");
//     let Errmessage = document.getElementById("messagesErr");
    

//     if (!userName) {
//         Errname.textContent = "Please Fill the Name Data";
//         isvalid = false
//     }
//      else {
//          Errname.textContent = "" 
//      }
//     const mobilePattern = /^[789][0-9]{9}$/
//     if (!userMobile) {
//          Errmobile.textContent = "Please Fill the Mobile Data"
//          isvalid = false
//      }
//      else if (!mobilePattern.test(userMobile)) {
//         Errmobile.textContent = "Please Fill the correct Mobile Data"
//         isvalid = false
//     }
//     else {
//         Errmobile.textContent = ""
       
//     }
//     const emailPattern = /[a-z0-9._%+\-]+@[a-z0-9.\-]+\.[a-z]/
//     if (!userEmail) {
//         Erremail.textContent = "Please Fill the email Data"
//         isvalid = false
//     }
//     else if (!emailPattern.test(userEmail)) {
//         Erremail.textContent = "Please Fill the correct email Data"
//         isvalid = false
//     }
//     else {
//         Erremail.textContent = ""
        
//     }

//      if (!userMessages) {
//         Errmessage.textContent = "Please Fill the Feedback Data"
//         isvalid = false
//     }
//     else {
//         Errmessage.textContent = ""
        
//     }


//     if (isvalid) {
//         const userInfo = {
//             userName,
//             userMobile,
//             userEmail,
//             userMessages,
            
//         }
//         console.log(userInfo);
//         alert("Data saved in Console part ...!!")


//         myFormData.reset();
//      }
     


// });






