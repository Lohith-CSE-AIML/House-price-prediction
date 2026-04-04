// VARIABLES
let  weight=parseInt(prompt("Enter your weight(kg)"));
let height=parseFloat(prompt("Enter your height(m)"));
let gender=prompt("Enter your gender as M or F");
let bmiCategory;

// BMI CALCULATION
let bmi=weight/ (height**2);

if(bmi < 18.5)
{
    bmiCategory='Underweight';
}
else if(bmi>=18.5 && bmi <25)
{
   bmiCategory='healthy';
}
else if(bmi >=25 && bmi <30)
{
    bmiCategory='Overweight';
}
else{
    bmiCategory='Obese';
}
// OUTPUT

let message= gender==='M' ? ` Hey bro your BMI is: ${bmi} and your bmi category is:${bmiCategory}`:` Hey lady your BMI is: ${bmi} and your bmi category is:${bmiCategory}`;
console.log(message);
/* 
ADD THE OUTPUT 
OVER HERE
*/
