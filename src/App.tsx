import { useState } from 'react';
import { Box, Button, Center, Heading, VStack } from "@chakra-ui/react";
import HomePage from './components/app/HomePage';

// 1. Export the Type to fix the error in HomePage.tsx
export type ViewState = 'HOME' | 'Project' | 'SETTINGS';

function App() {
  // 2. Create state to manage which view is shown
  const [view, setView] = useState<ViewState>('HOME');

  // Simple placeholder component for views that aren't built yet
  const PlaceholderView = ({ title }: { title: string }) => (
    <Center h="100vh">
      <VStack gap={4}>
        <Heading>{title}</Heading>
        <Button onClick={() => setView('HOME')}>Back to Home</Button>
      </VStack>
    </Center>
  );

  return (
    <Box>
      {/* 3. Render HomePage when view is HOME */}
      {view === 'HOME' && (
        <HomePage onNavigate={setView} />
      )}

      {/* Render Placeholders for other views */}
      {view === 'Project' && <PlaceholderView title="Project" />}
      {view === 'SETTINGS' && <PlaceholderView title="Settings" />}
    </Box>
  );
}

export default App;