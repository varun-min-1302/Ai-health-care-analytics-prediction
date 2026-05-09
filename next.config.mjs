/** @type {import('next').NextConfig} */
const nextConfig = {
  typescript: {
    ignoreBuildErrors: true,
  },
  images: {
    formats: ['image/avif', 'image/webp'],
    deviceSizes: [640, 750, 828, 1080, 1200, 1920, 2048, 3840],
    imageSizes: [16, 32, 48, 64, 96, 128, 256, 384],
  },
  // API Proxy to bypass CORS in development
  async rewrites() {
    return [
      {
        // Direct proxy to v1 backend's /predict endpoint
        source: '/api/predict',
        destination: 'http://localhost:8000/api/v1/predict',
      },
      {
        // Direct proxy to v1 backend's /dashboard endpoint
        source: '/api/dashboard',
        destination: 'http://localhost:8000/api/v1/dashboard',
      },
      {
        // Direct proxy to v1 backend's /generate-report endpoint
        source: '/api/generate-report',
        destination: 'http://localhost:8000/api/v1/generate-report',
      },
      {
        source: '/api/backend/:path*',
        destination: 'http://localhost:8000/api/v1/:path*',
      },
      {
        source: '/api/health',
        destination: 'http://localhost:8000/api/v1/health',
      },
    ]
  },
  // Enable React compiler optimizations
  reactStrictMode: true,
  // Optimize production builds
  productionBrowserSourceMaps: false,
  // Experimental features for better performance
  experimental: {
    optimizePackageImports: ['lucide-react', 'recharts', '@radix-ui/react-icons'],
  },
}

export default nextConfig
