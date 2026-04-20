// for (let i = 10; i >= 1; i--) {
//     console.log(i)
// }


// for (let i = 2; i <= 10; i+=2) {
//     console.log(i);
// }


// for (let i = 1; i <= 10; i++) {
//     console.log(`2 x ${i} = ${2 * i}`);
// }


// let sum = 0;
// for (let i = 1; i <= 5; i++) {
//     sum += i;
// }
// console.log(`Сумма = ${sum}`);



// let sum = 0;
// for (let i = 1; i <= 100; i++) {
//     if(i % 2 === 0) {
//         sum += i;
//     }
// }
// console.log(sum);



// let number = 36;
// for (let i = 1; i <= number; i++) {
//     if(number % i == 0){
//         console.log(i);
//     }
// }

// let a = 20
// while(a % 2 === 0) {
//     console.log(a)
// }

// let a = 5;
// while(a <= 10) {
//     console.log(a);
//     a++;
// }



// let number = 987654;
// let count = 0;
// while (number > 0){
//     number = Math.floor(number / 10);
//     count++;
// }
// console.log(count);

// let number = 123456;
// let reversed = 0;
// while(number > 0){
//     let digit = number % 10; // 12345 % 10 = 5
//     reversed = reversed * 10 + digit; // 0 * 10 + 5 = 5
//     number = Math.floor(number/10); // 123456 / 10 = 12345.6
//                                         // Math.floor(1234.5) = 1234
// }
// console.log(reversed)
// console.log(number)


// let number = 29;
// let isPrime = true;
//
// if(number < 2){
//     isPrime = false;
// }
// else{
//     for(let i = 2; i < number; i++){
//         if(number % i == 0){
//             isPrime = false;
//             break;
//         }
//     }
// }
// if(isPrime){
//     console.log(`${number} is prime`);
// }
// else
// {
//     console.log(`${number} is not prime`);
// }


// for (let i = 1; i <= 10; i++) {
//     if (i === 7){
//         break;
//     }
//     console.log(i);
// }

// for (let i = 0; i <= 10; i++) {
//     if(i === 7){
//         continue;
//     }
//     console.log(i);
// }