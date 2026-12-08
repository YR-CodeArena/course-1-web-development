<?php

header('Content-Type: application/json');

$method = $_SERVER['REQUEST_METHOD'];
$path = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH);

$PRODUCTS = [
    ['id' => 1, 'name' => 'Clean Code', 'category' => 'books', 'price' => 35.00],
    ['id' => 2, 'name' => 'Designing Data-Intensive Applications', 'category' => 'books', 'price' => 45.00],
    ['id' => 3, 'name' => 'Mechanical Keyboard', 'category' => 'electronics', 'price' => 120.00],
    ['id' => 4, 'name' => 'USB-C Hub', 'category' => 'electronics', 'price' => 40.00],
    ['id' => 5, 'name' => 'The Pragmatic Programmer', 'category' => 'books', 'price' => 42.00],
];

if ($method === 'GET' && $path === '/products') {
    $category = $_GET['category'] ?? null;
    $results = $PRODUCTS;

    if ($category !== null && $category !== '') {
        $results = array_values(array_filter(
            $PRODUCTS,
            fn($item) => strtolower($item['category']) === strtolower($category)
        ));
    }


http_response_code(200);
echo json_encode(['success' => true, 'count' =>
count($results), 'data' => $results]);
exit;
}

if ($method === 'POST' && $path === '/products') {
    $rawBody = file_get_contents('php://input');

    $data = json_decode($rawBody, true);

    $newProduct = [
        'id' => count($PRODUCTS) + 1,
        'name' => $data['name'],
        'category' => $data['category'] ?? 'general',
        'price' => (float) $data['price'],
    ];
    $PRODUCTS[] = $newProduct;

    http_response_code(201);
    echo json_encode(['success' => true, 'data' => $newProduct]);
    exit;
}

http_response_code(404);
echo json_encode(['success' => false, 'error' => 'Not Found']);
