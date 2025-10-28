import { clsx } from "clsx";
import { twMerge } from "tailwind-merge";

/**
 * Utility function to merge Tailwind CSS classes
 * @param {...any} inputs - Class names to merge
 * @returns {string} Merged class names
 */
export function cn(...inputs) {
  return twMerge(clsx(inputs));
}

/**
 * Theme utilities for consistent styling
 */
export const theme = {
  // Color palette from our custom CSS variables
  colors: {
    primary: {
      white: 'var(--white)',
      skyBlue: 'var(--sky-blue)',
      columbiaBlue: 'var(--columbia-blue)',
      mantis: 'var(--mantis)',
      raspberry: 'var(--raspberry)',
      white2: 'var(--white-2)',
      aero: 'var(--aero)',
      orangeWheel: 'var(--orange-wheel)',
    },
    gradients: {
      top: 'var(--gradient-top)',
      right: 'var(--gradient-right)',
      bottom: 'var(--gradient-bottom)',
      left: 'var(--gradient-left)',
      topRight: 'var(--gradient-top-right)',
      bottomRight: 'var(--gradient-bottom-right)',
      topLeft: 'var(--gradient-top-left)',
      bottomLeft: 'var(--gradient-bottom-left)',
      radial: 'var(--gradient-radial)',
    }
  },
  
  // Animation presets
  animations: {
    fadeIn: 'animate-fade-in',
    slideUp: 'animate-slide-up',
    slideDown: 'animate-slide-down',
    slideLeft: 'animate-slide-left',
    slideRight: 'animate-slide-right',
    scaleIn: 'animate-scale-in',
    bounce: 'animate-bounce-soft',
    pulse: 'animate-pulse-soft',
    float: 'animate-float',
    glow: 'animate-glow',
  },
  
  // Shadow presets
  shadows: {
    soft: 'shadow-soft',
    medium: 'shadow-medium',
    large: 'shadow-large',
    colored: 'shadow-colored',
    glow: 'shadow-glow',
  },
  
  // Border radius presets
  radius: {
    sm: 'rounded-sm',
    md: 'rounded-md',
    lg: 'rounded-lg',
    xl: 'rounded-xl',
    '2xl': 'rounded-2xl',
    '3xl': 'rounded-3xl',
    full: 'rounded-full',
  },
  
  // Spacing presets
  spacing: {
    xs: 'p-2',
    sm: 'p-4',
    md: 'p-6',
    lg: 'p-8',
    xl: 'p-12',
  }
};

/**
 * Component variant utilities using class-variance-authority
 */
export const variants = {
  button: {
    base: 'inline-flex items-center justify-center rounded-md text-sm font-medium transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-50',
    variants: {
      variant: {
        default: 'bg-primary text-primary-foreground hover:bg-primary/90',
        destructive: 'bg-destructive text-destructive-foreground hover:bg-destructive/90',
        outline: 'border border-input bg-background hover:bg-accent hover:text-accent-foreground',
        secondary: 'bg-secondary text-secondary-foreground hover:bg-secondary/80',
        ghost: 'hover:bg-accent hover:text-accent-foreground',
        link: 'text-primary underline-offset-4 hover:underline',
        gradient: 'bg-gradient-to-r from-blue-500 to-purple-600 text-white hover:from-blue-600 hover:to-purple-700',
      },
      size: {
        default: 'h-10 px-4 py-2',
        sm: 'h-9 rounded-md px-3',
        lg: 'h-11 rounded-md px-8',
        icon: 'h-10 w-10',
      },
    },
    defaultVariants: {
      variant: 'default',
      size: 'default',
    },
  },
  
  card: {
    base: 'rounded-lg border bg-card text-card-foreground shadow-sm transition-all duration-200',
    variants: {
      variant: {
        default: 'border-border',
        elevated: 'shadow-lg hover:shadow-xl',
        gradient: 'bg-gradient-to-br from-white to-gray-50 border-0',
        glass: 'bg-white/80 backdrop-blur-sm border-white/20',
      },
      padding: {
        none: '',
        sm: 'p-4',
        md: 'p-6',
        lg: 'p-8',
      },
    },
    defaultVariants: {
      variant: 'default',
      padding: 'md',
    },
  }
};