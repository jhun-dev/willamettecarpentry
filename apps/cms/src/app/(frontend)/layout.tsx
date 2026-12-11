import React from 'react'

export const metadata = {
  title: 'Willamette CMS',
  description: 'Payload CMS for Willamette Carpentry',
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body style={{ margin: 0, fontFamily: 'system-ui, sans-serif' }}>{children}</body>
    </html>
  )
}
