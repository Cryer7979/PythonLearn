import './globals.css';
import LayoutComponent from '../components/Layout';

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang='de'>
      <body>
        <LayoutComponent>
          {children}
        </LayoutComponent>
      </body>
    </html>
  );
}
