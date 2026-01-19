"use client";

import { 
  Box, 
  Container, 
  Heading, 
  VStack, 
  HStack,
  Text,
  Center
} from "@chakra-ui/react";
import { LayoutGrid, Settings as SettingsIcon } from "lucide-react";
import type { ViewState } from "../../App";

interface HomePageProps {
  onNavigate: (view: ViewState) => void;
}

export default function HomePage({ onNavigate }: HomePageProps) {
  return (
    <Box minH="100vh" bg="bg" color="fg" display="flex" flexDirection="column">
      <Box 
        as="header" 
        borderBottomWidth="1px" 
        borderColor="border"
        pt="calc(2.5rem + env(safe-area-inset-top))" // Changed from py={10} (2.5rem)
        pb={10}
        px={4} 
        bg="bg.subtle"
      >
        <Container maxW="4xl">
          <Heading size="3xl" letterSpacing="tight" textAlign="center">
            Project Name
          </Heading>
        </Container>
      </Box>

      <Center flex="1" px={6}>
        <Container maxW="md">
          <VStack gap={5} align="stretch" width="full">
            <OptionCard 
              title="Project" 
              description="View your saved projects" 
              icon={<LayoutGrid size={20} />} 
              onClick={() => onNavigate('Project')}
            />
            <OptionCard 
              title="Settings" 
              description="Manage your account and preferences" 
              icon={<SettingsIcon size={20} />} 
              // UPDATED: Navigate to SETTINGS
              onClick={() => onNavigate('SETTINGS')}
            />
          </VStack>
        </Container>
      </Center>
    </Box>
  );
}

interface OptionCardProps {
  title: string;
  description: string;
  icon: React.ReactNode;
  onClick?: () => void;
}

const OptionCard = ({ title, description, icon, onClick }: OptionCardProps) => {
  return (
    <Box
      as="button"
      onClick={onClick}
      width="full"
      p={6}
      bg="bg.panel"
      borderRadius="2xl"
      borderWidth="1px"
      borderColor="border"
      textAlign="left"
      transition="all 0.2s"
      _active={{ transform: "scale(0.98)" }}
      _hover={{ borderColor: "blue.500", bg: "bg.muted" }}
    >
      <VStack align="start" gap={3}>
        <HStack gap={4}>
          <Center 
            color="blue.400" 
            p={2.5} 
            bg="blue.950" 
            borderRadius="lg"
          >
            {icon}
          </Center>
          <Text fontWeight="bold" fontSize="xl">
            {title}
          </Text>
        </HStack>
        <Text fontSize="md" color="fg.muted" pl={1}>
          {description}
        </Text>
      </VStack>
    </Box>
  );
};