// function factorial(n){
//   if(n === 1) return 1;
//   return n * factorial(n - 1);
// }
// console.log(factorial(5));

// function fib(n){
//   if(n === 0) return 0;
//   if(n === 1) return 1;
//   return fib(n - 1) + fib(n - 2);
// }
// console.log(fib(6));
//
// // 0, 1, 1, 2, 3, 5, 8, 13, 21 ....


// function sumArr(arr, i = 0){
//   if(i ===arr.length) return 0;
//   return arr[i] + sumArr(arr, i + 1);
// }
// console.log(sumArr([2,5,3,10]));
//
// // sumArr(0) = 2 + sumArr(1)
// // sumArr(1) = 5 + sumArr(2)
// // sumArr(2) = 3 + sumArr(3)
// // sumArr(3) = 10 + sumArr(4)
// // sumArr(4) = 0
// // 10 + 0 -> 10 + 3 = 13 -> 5 + 13 = 18 -> 18 + 2 = 20

//
// function reverseStr(s){
//   if(s.length <= 1) return s;
//   return reverseStr(s.slice(1)) + s[0];
// }
// console.log(reverseStr("hello"));

// reverse("hello) = reverse("ello") + "h"
// reverse("ello" = reverse("llo") + "e"
// reverse("llo") = reverse("lo") + "l"
// reverse("lo") = reverse("o") + "l"
// reverse("o") = "o"
// "o" + "l" = "ol"
// "ol" + "l" = "oll"
// "oll" + "e" = "olle"
// "olle" + "h" = "olleh"


// function findIndex(arr, target, i = 0){
//   if(i === arr.length) return -1;
//   if(arr[i] === target) return i;
//   return findIndex(arr, target, i + 1);
// }
// console.log(findIndex([4,7,2,9,5], 9))
// console.log(findIndex([4,7,2,9,5], 6))