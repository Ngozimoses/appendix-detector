<?php
/**
 * PHP Proxy for Django Application
 * This is a temporary solution until Python support is available
 */
header("HTTP/1.1 503 Service Temporarily Unavailable");
header("Retry-After: 3600"); // 1 hour
?>
<!DOCTYPE html>
<html>
<head>
    <title>Appendix Detector - Coming Soon</title>
    <style>
        body { 
            font-family: Arial, sans-serif; 
            text-align: center; 
            padding: 50px; 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }
        .container {
            background: rgba(255,255,255,0.1);
            padding: 40px;
            border-radius: 10px;
            backdrop-filter: blur(10px);
            max-width: 600px;
            margin: 0 auto;
        }
        .contact {
            margin-top: 20px;
            padding: 20px;
            background: rgba(255,255,255,0.2);
            border-radius: 5px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🚧 Appendix Detection System</h1>
        <h2>Currently Under Maintenance</h2>
        <p>Our advanced appendicitis detection system is being upgraded with new features.</p>
        <p>This AI-powered tool will be available again shortly with improved accuracy and performance.</p>
        
        <div class="contact">
            <h3>📞 Need Immediate Assistance?</h3>
            <p>For medical emergencies, please contact healthcare professionals directly.</p>
            <p>For technical support: contact@greatvalleyepoxy.com</p>
        </div>
        
        <p style="margin-top: 30px; font-size: 0.9em;">
            Expected to be back online within 24-48 hours.
        </p>
    </div>
</body>
</html>