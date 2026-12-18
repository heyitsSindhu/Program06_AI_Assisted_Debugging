const assert=require('assert'); const c=require('../fixed_code/shopping_cart_fixed');
c.cart.length=0;c.addItem('Notebook','100',2);c.addItem('Pen',10,3);
assert.strictEqual(c.getCartTotal(),230);assert.strictEqual(c.applyDiscount(200,.1),180);
c.removeItem('Pen');assert.strictEqual(c.getCartTotal(),200);
assert.throws(()=>c.addItem('Bad',-2,1),TypeError);assert.throws(()=>c.applyDiscount(100,2),RangeError);
console.log('All shopping cart tests passed');
