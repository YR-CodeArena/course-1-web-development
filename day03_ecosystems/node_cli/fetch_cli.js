async function main() {
  const response = await fetch('http://localhost:8003/products');
  if (!response.ok) {
    throw new Error(`HTTP error: ${response.status}`);
  }

  const payload = await response.json();
  const products = payload.data;

  const expensive = products.filter((item) => item.price > 50);

  console.log('ID  | Title                               | Price');
  console.log('----+-------------------------------------+---------');

  for (const item of expensive) {
    const id = String(item.id).padEnd(3);
    const title = item.name.slice(0, 35).padEnd(35);
    const price = `$${item.price.toFixed(2)}`.padStart(8);
    console.log(`${id} | ${title} | ${price}`);
  }

  console.log(`\nTotal items over $50: ${expensive.length}`);
}

main().catch((err) => {
  console.error('Failed to fetch products:', err.message);
  process.exit(1);
});
