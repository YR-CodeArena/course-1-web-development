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

function sendJson(int $status, array $payload): void {
    http_response_code($status);
    echo json_encode($payload);
    exit;
}

if ($method === 'GET' && $path === '/products') {
    $category = $_GET['category'] ?? null;
    $results = $PRODUCTS;

    if ($category !== null && $category !== '') {
        $results = array_values(array_filter(
            $PRODUCTS,
            fn($item) => strtolower($item['category']) === strtolower($category)
        ));
    }

    sendJson(200, ['success' => true, 'count' => count($results), 'data' => $results]);
}

if ($method === 'POST' && $path === '/products') {

    $contentType = $_SERVER['CONTENT_TYPE'] ?? '';
    if (stripos($contentType, 'application/json') === false) {
        sendJson(400, ['success' => false, 'error' => 'Content-Type must be application/json']);
    }

    try {
        $rawBody = file_get_contents('php://input');
        $data = json_decode($rawBody, true, 512, JSON_THROW_ON_ERROR);
        if (!is_array($data)) {
            throw new InvalidArgumentException('Invalid JSON object');
        }
    } catch (Throwable $e) {
        sendJson(400, ['success' => false, 'error' => 'Invalid JSON payload']);
    }

    $name = $data['name'] ?? null;
    $price = $data['price'] ?? null;

    if (!is_string($name) || trim($name) === '') {
        sendJson(400, ['success' => false, 'error' => "Field 'name' is required"]);
    }

    if (!is_numeric($price) || is_bool($price) || (float) $price <= 0) {
        sendJson(400, ['success' => false, 'error' => "Field 'price' must be a positive number"]);
    }

    $newProduct = [
        'id' => count($PRODUCTS) + 1,
        'name' => trim($name),
        'category' => trim((string) ($data['category'] ?? 'general')) ?: 'general',
        'price' => (float) $price,
    ];
    $PRODUCTS[] = $newProduct;

    sendJson(201, ['success' => true, 'data' => $newProduct]);
}

sendJson(404, ['success' => false, 'error' => 'Not Found']);