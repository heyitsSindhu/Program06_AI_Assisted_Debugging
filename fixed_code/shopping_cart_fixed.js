const cart=[];
function addItem(name,price,quantity){
 if(typeof name!=='string'||!name.trim()) throw new TypeError('Name required');
 price=Number(price); if(!Number.isFinite(price)||price<0) throw new TypeError('Invalid price');
 if(!Number.isInteger(quantity)||quantity<=0) throw new TypeError('Invalid quantity');
 cart.push({name:name.trim(),price,quantity,total:price*quantity});
}
function getCartTotal(){return cart.reduce((sum,item)=>sum+item.total,0);}
function applyDiscount(total,rate){if(!Number.isFinite(rate)||rate<0||rate>1)throw new RangeError('Rate must be 0..1');return total*(1-rate);}
function removeItem(name){const i=cart.findIndex(x=>x.name===name);if(i!==-1)cart.splice(i,1);}
module.exports={cart,addItem,getCartTotal,applyDiscount,removeItem};
if(require.main===module){addItem('Notebook','100',2);addItem('Pen',10,3);console.log('Total:',getCartTotal());console.log('After 10%:',applyDiscount(getCartTotal(),0.1));}
