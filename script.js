// ------------------------------------
// Stock Prediction Form Validation
// ------------------------------------

document.addEventListener("DOMContentLoaded", function () {


    const form = document.getElementById("predictionForm");


    if (form) {


        form.addEventListener("submit", function (event) {


            const symbol = document.getElementById("symbol").value.trim();



            if (symbol === "") {


                event.preventDefault();


                alert(
                    "Please enter stock symbol"
                );


            }


        });


    }



});




// ------------------------------------
// Show Loading Message
// ------------------------------------

function showLoading(){


    let result = document.getElementById(
        "result"
    );


    if(result){


        result.innerHTML = `

        <div class="loading">

            Predicting stock price...

        </div>

        `;


    }


}




// ------------------------------------
// Price Format Function
// ------------------------------------

function formatPrice(price){


    return Number(price)
    .toFixed(2);



}




// ------------------------------------
// Logout Confirmation
// ------------------------------------

function logoutConfirm(){


    let confirmLogout = confirm(
        "Are you sure you want to logout?"
    );


    return confirmLogout;


}




// ------------------------------------
// Mobile Menu Toggle
// ------------------------------------

function toggleMenu(){


    let menu = document.getElementById(
        "menu"
    );


    if(menu){


        menu.classList.toggle(
            "active"
        );


    }


}