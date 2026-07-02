# ShareVibe - Social Media Platform

A comprehensive full-stack social media application built with the MERN stack, featuring real-time messaging, video calling, posts, groups, events, and more.

## 🚀 Features

### Core Features
- **User Authentication & Authorization**
  - Secure JWT-based authentication
  - Access and refresh tokens
  - Role-based access control (User/Admin)

- **Posts & Content Sharing**
  - Create posts with text, images, audio, and video
  - Like and comment on posts
  - Save posts for later
  - Infinite scroll pagination
  - Real-time post updates

- **Social Features**
  - Friend requests and management
  - User profiles with privacy settings
  - Search users by keyword
  - Follow/unfollow functionality

- **Real-time Communication**
  - Real-time messaging using Socket.io
  - Group messaging
  - Media sharing in messages
  - Voice messages with noise reduction
  - Scheduled messages

- **Video Calling**
  - Video conferencing using Agora SDK
  - One-on-one and group video calls
  - Screen sharing support

- **Groups**
  - Create and manage groups
  - Group messaging
  - Group member management
  - Group settings

- **Events & Announcements**
  - Create and manage events
  - Event reminders with push notifications
  - Public announcements
  - Event calendar

- **Additional Features**
  - Push notifications (Firebase Cloud Messaging)
  - Admin dashboard
  - Audio processing service (Python/Flask)
  - File upload and management
  - Responsive design with Chakra UI

## 🛠️ Tech Stack

### Frontend
- **React 18** - UI library
- **Chakra UI** - Component library
- **React Router** - Routing
- **Axios** - HTTP client
- **Socket.io-client** - Real-time communication
- **Firebase** - Push notifications
- **Zegocloud/Zego SDK** - Video calling
- **React Hook Form** - Form management
- **Zod** - Schema validation

### Backend
- **Node.js** - Runtime environment
- **Express.js** - Web framework
- **MongoDB** - Database
- **Mongoose** - ODM
- **Socket.io** - WebSocket server
- **JWT** - Authentication
- **bcryptjs** - Password hashing
- **Multer** - File uploads
- **GridFS** - File storage
- **Node-cron** - Scheduled tasks
- **Agora SDK** - Video calling tokens
- **Firebase Admin SDK** - Push notifications

### Additional Services
- **Python/Flask** - Audio processing service (noise reduction)

## 📋 Prerequisites

- Node.js (v18.x or higher)
- MongoDB (local or cloud instance)
- Python 3.x (for audio processing service - optional)
- npm or yarn

## 🔧 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/engr-muhammad-mansoor/sharevibe.git
cd sharevibe
```

### 2. Backend Setup

```bash
cd server
npm install
```

Create a `.env` file in the `server` directory:

```env
# Server Configuration
PORT=4000

# MongoDB Database
MONGO_URL=mongodb://localhost:27017/sharevibe

# JWT Secrets
ACCESS_TOKEN_SECRET=your_access_token_secret_here
REFRESH_TOKEN_SECRET=your_refresh_token_secret_here

# Agora Video Calling (Optional)
AGORA_APP_ID=your_agora_app_id
AGORA_APP_CERTIFICATE=your_agora_app_certificate

# Firebase Admin SDK (Optional - for push notifications)
FIREBASE_PROJECT_ID=your_firebase_project_id
FIREBASE_PRIVATE_KEY=your_firebase_private_key
FIREBASE_CLIENT_EMAIL=your_firebase_client_email
```

**Note:** If you want to use Firebase push notifications, you'll also need to add your Firebase Admin SDK JSON file to the server directory and update the code in `server/app/index.js`.

### 3. Frontend Setup

```bash
# From the root directory
npm install
```

Create a `.env` file in the root directory:

```env
# React App Configuration
REACT_APP_API_URL=http://localhost:4000

# Firebase Configuration (for client-side)
REACT_APP_FIREBASE_API_KEY=your_firebase_api_key
REACT_APP_FIREBASE_AUTH_DOMAIN=your-project.firebaseapp.com
REACT_APP_FIREBASE_PROJECT_ID=your-project-id
REACT_APP_FIREBASE_STORAGE_BUCKET=your-project.appspot.com
REACT_APP_FIREBASE_MESSAGING_SENDER_ID=123456789012
REACT_APP_FIREBASE_APP_ID=1:123456789012:web:abcdef1234567890
REACT_APP_FIREBASE_VAPID_KEY=your_vapid_key
```

Update `src/firebase.js` with your Firebase configuration.

### 4. Python Audio Processing Service (Optional)

```bash
cd python-script
pip install -r requirements.txt
```

This service is used for audio noise reduction. Update the `AudioSegment.converter` path in `python-script/app.py` to point to your FFmpeg installation.

## 🚀 Running the Application

### Start MongoDB

Make sure MongoDB is running on your system or update the `MONGO_URL` in the backend `.env` file to point to your MongoDB instance.

### Start Backend Server

```bash
cd server
npm run dev    # Development mode with nodemon
# or
npm start      # Production mode
```

The server will run on `http://localhost:4000`

### Start Frontend Development Server

```bash
# From the root directory
npm start
```

The frontend will run on `http://localhost:3000`

### Start Python Audio Service (Optional)

```bash
cd python-script
python app.py
```

## 📁 Project Structure

```
sharevibe/
├── public/                 # Static files
├── src/                    # Frontend source code
│   ├── components/         # Reusable components
│   ├── contexts/           # React contexts
│   ├── hooks/              # Custom hooks
│   ├── pages/              # Page components
│   │   ├── admin/          # Admin pages
│   │   ├── auth/           # Authentication pages
│   │   └── user/           # User pages
│   ├── routes/             # Routing configuration
│   ├── utils/              # Utility functions
│   └── App.jsx             # Main app component
├── server/                 # Backend source code
│   ├── app/                # Express app configuration
│   ├── config/             # Configuration files
│   ├── controllers/        # Route controllers
│   ├── middleware/         # Custom middleware
│   ├── models/             # Mongoose models
│   ├── routes/             # API routes
│   ├── services/           # Business logic
│   ├── uploads/            # Uploaded files
│   ├── utils/              # Utility functions
│   └── server.js           # Server entry point
├── python-script/          # Audio processing service
│   ├── app.py              # Flask application
│   └── requirements.txt    # Python dependencies
└── README.md
```

## 🔐 Environment Variables

### Backend (.env)
- `PORT` - Server port (default: 4000)
- `MONGO_URL` - MongoDB connection string
- `ACCESS_TOKEN_SECRET` - JWT access token secret
- `REFRESH_TOKEN_SECRET` - JWT refresh token secret
- `AGORA_APP_ID` - Agora application ID (optional)
- `AGORA_APP_CERTIFICATE` - Agora application certificate (optional)
- `FIREBASE_PROJECT_ID` - Firebase project ID (optional)
- `FIREBASE_PRIVATE_KEY` - Firebase private key (optional)
- `FIREBASE_CLIENT_EMAIL` - Firebase client email (optional)

### Frontend (.env)
- `REACT_APP_API_URL` - Backend API URL
- Firebase configuration variables (for push notifications)

## 🔌 API Endpoints

### Authentication
- `POST /api/auth/signup` - User registration
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout
- `POST /api/auth/refresh` - Refresh access token

### Posts
- `GET /api/post/:page/:size` - Get paginated posts
- `POST /api/post/create` - Create a new post
- `PUT /api/post/like` - Like/unlike a post
- `POST /api/post/comment` - Add comment to post

### User
- `GET /api/user/profile` - Get user profile
- `PUT /api/user/profile` - Update user profile
- `GET /api/user/search` - Search users
- `POST /api/user/friend-request` - Send friend request
- `GET /api/user/friend-requests` - Get friend requests
- `POST /api/user/accept-request` - Accept friend request

### Groups
- `GET /api/user/groups` - Get user groups
- `POST /api/user/create-group` - Create a group
- `GET /api/user/group-messages/:groupId` - Get group messages

### Events & Announcements
- `GET /api/user/events` - Get events
- `GET /api/user/announcements` - Get announcements

## 🔒 Security Features

- JWT-based authentication
- Password hashing with bcryptjs
- Input validation with Zod
- XSS protection
- MongoDB injection prevention
- Rate limiting
- Helmet.js for security headers
- CORS configuration

## 🎨 UI/UX

- Modern and responsive design
- Chakra UI component library
- Dark mode support (ready for implementation)
- Loading states and skeletons
- Toast notifications
- Smooth animations with Framer Motion

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License.

## 👨‍💻 Author

Your Name

## 🙏 Acknowledgments

- Chakra UI for the amazing component library
- Socket.io for real-time functionality
- Agora for video calling capabilities
- Firebase for push notifications
- MongoDB for the database
- All other open-source contributors

## 📞 Contact

For questions or support, please open an issue in the repository.

---

**Note:** Make sure to replace all placeholder values in configuration files with your actual credentials before running the application.
