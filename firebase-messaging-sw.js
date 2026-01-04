importScripts('https://www.gstatic.com/firebasejs/9.0.0/firebase-app-compat.js');
importScripts('https://www.gstatic.com/firebasejs/9.0.0/firebase-messaging-compat.js');

firebase.initializeApp({
    apiKey: "AIzaSyBwQwp2zmhcKR-LpLIBvdz5t_dbbykeNsI",
    authDomain: "sharevib-otp.firebaseapp.com",
    projectId: "sharevib-otp",
    storageBucket: "sharevib-otp.appspot.com",
    messagingSenderId: "19072789263",
    appId: "1:19072789263:web:127a057954f33518712c7a"
})


const messaging = firebase.messaging();

messaging.onBackgroundMessage(function (payload) {
    console.log('Received background message ', payload);

    const notificationTitle = payload.notification.title;
    const notificationOptions = {
        body: payload.notification.body,
    };

    self.registration.showNotification(notificationTitle,
        notificationOptions);
});


// In firebase-messaging-sw.js
messaging.onBackgroundMessage(function (payload) {
    console.log('Received background message ', payload);
    // ... rest of your code
});

self.addEventListener('push', function(event) {
    console.log('Push event received', event);
});