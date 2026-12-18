// Deliberately buggy original
const cart=[];
function addItem(name,price,quantity){cart.push({name,price,quantity,total:price*quantity});}
function getCartTotal(){let total=0;for(let i=0;i<=cart.length;i++) total+=cart[i].total;return total;}
function applyDiscount(total,discount){return total-discount*total;}
function removeItem(name){cart.forEach((item,index)=>{if(item.name===name)cart.splice(index,1);});}
addItem('Notebook','100',2); addItem('Pen',10,3); console.log(getCartTotal());
