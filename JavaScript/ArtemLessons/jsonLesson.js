// Object
// const user = {
//   id: 1,
//   name: "Artem",
//   isAdmin: false,
//   skills: ["JS", "React"]
// };
// // const json = JSON.stringify(user, null, 2);
// // console.log(json);
// const json2 = JSON.stringify(user, ["id", "name"], 2);
// console.log(json2);

//JSON
// const json = '{"id":1,"name":"Artem","isAdmin":false,"skills":["JS","React"]}'
// const obj = JSON.parse(json);
// console.log(JSON.stringify(obj.name));


// try{
//   const bad = {"name": "Murad"};
//   const data = JSON.parse(bad);
//
// }
// catch(err){
//   console.log(err);
// }


//
// const user1 = {
//   id: 1,
//   name: "Murad",
//   password: "123456",
//   toJSON(){
//     return {
//       id: this.id,
//       name: this.name,
//     };
//   }
// }
// const user2 = {
//   id: 65,
//   name: "Artem",
//   isAdmin: false,
//   skills: ["JS", "React"],
//   toJSON(){
//     return {
//       id: this.id,
//       name: user1.name,
//     };
//   }
// };
// console.log(JSON.stringify(user1));
// console.log(JSON.stringify(user2));