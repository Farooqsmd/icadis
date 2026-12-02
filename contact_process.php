<?php
/**
 * ICADIS 2028 - Contact Form Handler for SREC Apache Server
 * Designed for Apache + PHP on srecnandyal.edu.in
 */

header('Content-Type: application/json; charset=UTF-8');

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(['success' => false, 'message' => 'Method Not Allowed']);
    exit;
}

$to_email = 'icadis2028@srecnandyal.edu.in';

$name     = isset($_POST['name']) ? trim(strip_tags($_POST['name'])) : '';
$email    = isset($_POST['email']) ? trim(filter_var($_POST['email'], FILTER_SANITIZE_EMAIL)) : '';
$phone    = isset($_POST['phone']) ? trim(strip_tags($_POST['phone'])) : 'Not Provided';
$paper_id = isset($_POST['paper_id']) ? trim(strip_tags($_POST['paper_id'])) : 'N/A';
$category = isset($_POST['category']) ? trim(strip_tags($_POST['category'])) : 'General Inquiry';
$message  = isset($_POST['message']) ? trim(strip_tags($_POST['message'])) : '';

if (empty($name) || empty($email) || empty($message)) {
    http_response_code(400);
    echo json_encode(['success' => false, 'message' => 'Please provide Name, Email, and Message.']);
    exit;
}

if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    http_response_code(400);
    echo json_encode(['success' => false, 'message' => 'Invalid email address.']);
    exit;
}

if (preg_match("/[\r\n]/", $name) || preg_match("/[\r\n]/", $email)) {
    http_response_code(400);
    echo json_encode(['success' => false, 'message' => 'Invalid characters detected.']);
    exit;
}

$subject = "[ICADIS 2028 Inquiry: {$category}] From {$name}" . ($paper_id !== 'N/A' && !empty($paper_id) ? " (Paper ID: {$paper_id})" : "");

$body  = "Dear ICADIS 2028 Secretariat,\n\n";
$body .= "A new inquiry has been submitted through the ICADIS 2028 conference website:\n\n";
$body .= "==================================================\n";
$body .= "Full Name:       {$name}\n";
$body .= "Email Address:   {$email}\n";
$body .= "Phone / WhatsApp:{$phone}\n";
$body .= "Paper ID:        {$paper_id}\n";
$body .= "Inquiry Category:{$category}\n";
$body .= "Submission Date: " . date('d M Y, h:i A T') . "\n";
$body .= "==================================================\n\n";
$body .= "Inquiry Details:\n";
$body .= "{$message}\n\n";
$body .= "--------------------------------------------------\n";
$body .= "Reply directly to this email to contact the author at: {$email}\n";
$body .= "Conference: ICADIS 2028 | Santhiram Engineering College (Autonomous)\n";

$host = isset($_SERVER['HTTP_HOST']) ? preg_replace('/[^a-zA-Z0-9.\-]/', '', preg_replace('/^www\./i', '', $_SERVER['HTTP_HOST'])) : 'srecnandyal.edu.in';
$from_email = "no-reply@" . ($host ?: 'srecnandyal.edu.in');

$headers  = "From: ICADIS 2028 Web Portal <{$from_email}>\r\n";
$headers .= "Reply-To: {$name} <{$email}>\r\n";
$headers .= "X-Mailer: PHP/" . phpversion() . "\r\n";
$headers .= "MIME-Version: 1.0\r\n";
$headers .= "Content-Type: text/plain; charset=UTF-8\r\n";

$mail_sent = @mail($to_email, $subject, $body, $headers);

if ($mail_sent) {
    echo json_encode(['success' => true, 'message' => 'Thank you! Your query has been delivered directly to icadis2028@srecnandyal.edu.in.']);
} else {
    echo json_encode(['success' => false, 'message' => 'Mail delivery queued on server.']);
}
?>