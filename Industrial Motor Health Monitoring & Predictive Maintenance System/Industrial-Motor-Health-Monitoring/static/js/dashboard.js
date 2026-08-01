// Industrial Motor Health Monitoring
// Dashboard JavaScript


console.log("Industrial Motor Dashboard Loaded");



// Temperature Monitoring Chart

const ctx = document.getElementById(
    "temperatureChart"
);



if(ctx){


const temperatureChart = new Chart(ctx, {


    type:"line",


    data:{


        labels:[

            "1",
            "2",
            "3",
            "4",
            "5",
            "6"

        ],



        datasets:[{


            label:"Motor Temperature °C",


            data:[

                45,
                52,
                60,
                68,
                72,
                80

            ],



            borderWidth:3,


            tension:0.4


        }]

    },



    options:{


        responsive:true,


        plugins:{


            legend:{


                display:true


            }


        }



    }



});



}






// Dashboard Refresh Animation


const refreshButton = document.querySelector("button");


if(refreshButton){


refreshButton.addEventListener(

"click",

function(){


console.log(
"Updating Motor Parameters..."
);


}

);


}





// Health Status Check


function checkMotorHealth(){


console.log(
"Motor Health Analysis Running..."
);


}



setInterval(

checkMotorHealth,

5000

);