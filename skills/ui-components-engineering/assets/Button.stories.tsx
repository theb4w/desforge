import React from 'react';
import type { Meta, StoryObj } from '@storybook/react';
import { expect, fn, userEvent, within } from '@storybook/test';
import { Button } from './Button';

const PlusIcon = () => (
  <svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true" focusable="false">
    <path
      d="M8 3.25v9.5M3.25 8h9.5"
      stroke="currentColor"
      strokeWidth="1.75"
      strokeLinecap="round"
    />
  </svg>
);

const ArrowRightIcon = () => (
  <svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true" focusable="false">
    <path
      d="M3.25 8h9.5m0 0-3.5-3.5M12.75 8l-3.5 3.5"
      stroke="currentColor"
      strokeWidth="1.75"
      strokeLinecap="round"
      strokeLinejoin="round"
    />
  </svg>
);

const meta = {
  title: 'Primitives/Button',
  component: Button,
  tags: ['autodocs'],
  parameters: {
    layout: 'centered',
    docs: {
      description: {
        component:
          'Accessible, tokenized Button primitive supporting semantic variants, ergonomic sizes, layout-shift-free loading, and keyboard-focusable soft-disabled states.',
      },
    },
    a11y: {
      config: {
        rules: [
          { id: 'color-contrast', enabled: true },
          { id: 'button-name', enabled: true },
          { id: 'target-size', enabled: true },
        ],
      },
      options: {
        runOnly: {
          type: 'tag',
          values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'],
        },
      },
    },
  },
  argTypes: {
    variant: {
      control: 'select',
      options: ['primary', 'secondary', 'ghost', 'destructive'],
      description: 'Semantic visual hierarchy mapped to Tier 3 button tokens.',
      table: {
        category: 'Appearance',
        defaultValue: { summary: 'primary' },
      },
    },
    size: {
      control: 'inline-radio',
      options: ['sm', 'md', 'lg'],
      description: 'Control height and padding scale.',
      table: {
        category: 'Appearance',
        defaultValue: { summary: 'md' },
      },
    },
    fullWidth: {
      control: 'boolean',
      description: 'Stretches the button to fill 100% of its parent container.',
      table: {
        category: 'Layout',
        defaultValue: { summary: 'false' },
      },
    },
    loading: {
      control: 'boolean',
      description: 'Displays a centered spinner without changing button width and blocks activation.',
      table: {
        category: 'State',
        defaultValue: { summary: 'false' },
      },
    },
    loadingText: {
      control: 'text',
      description: 'Screen-reader live-region announcement spoken while loading.',
      table: {
        category: 'Accessibility',
        defaultValue: { summary: 'Loading' },
      },
    },
    disabled: {
      control: 'boolean',
      description: 'Native hard disabled state (removed from tab order).',
      table: {
        category: 'State',
        defaultValue: { summary: 'false' },
      },
    },
    softDisabled: {
      control: 'boolean',
      description: 'Focusable aria-disabled="true" state that blocks click and keyboard activation.',
      table: {
        category: 'State',
        defaultValue: { summary: 'false' },
      },
    },
    onClick: {
      action: 'clicked',
      table: { category: 'Events' },
    },
  },
  args: {
    children: 'Save changes',
    variant: 'primary',
    size: 'md',
    fullWidth: false,
    loading: false,
    disabled: false,
    softDisabled: false,
    onClick: fn(),
  },
} satisfies Meta<typeof Button>;

export default meta;
type Story = StoryObj<typeof meta>;

export const Primary: Story = {
  args: {
    variant: 'primary',
    children: 'Publish release',
  },
  play: async ({ args, canvasElement, step }) => {
    const canvas = within(canvasElement);
    const button = canvas.getByRole('button', { name: 'Publish release' });

    await step('Click triggers onClick handler', async () => {
      await userEvent.click(button);
      await expect(args.onClick).toHaveBeenCalledTimes(1);
    });

    await step('Keyboard Enter and Space activate focused button', async () => {
      button.focus();
      await expect(button).toHaveFocus();
      await userEvent.keyboard('{Enter}');
      await userEvent.keyboard(' ');
      await expect(args.onClick).toHaveBeenCalledTimes(3);
    });
  },
};

export const Secondary: Story = {
  args: {
    variant: 'secondary',
    children: 'Cancel edit',
  },
};

export const Ghost: Story = {
  args: {
    variant: 'ghost',
    children: 'View changelog',
  },
};

export const Destructive: Story = {
  args: {
    variant: 'destructive',
    children: 'Delete workspace',
  },
};

export const Sizes: Story = {
  render: (args) => (
    <div style={{ display: 'flex', alignItems: 'center', gap: 'var(--ds-layout-gap-md, 1rem)' }}>
      <Button {...args} size="sm">
        Small action
      </Button>
      <Button {...args} size="md">
        Medium action
      </Button>
      <Button {...args} size="lg">
        Large action
      </Button>
    </div>
  ),
};

export const WithIcons: Story = {
  render: (args) => (
    <div style={{ display: 'flex', alignItems: 'center', gap: 'var(--ds-layout-gap-md, 1rem)' }}>
      <Button {...args} leadingIcon={<PlusIcon />}>
        Create token
      </Button>
      <Button {...args} variant="secondary" trailingIcon={<ArrowRightIcon />}>
        Continue setup
      </Button>
    </div>
  ),
};

export const Loading: Story = {
  args: {
    loading: true,
    loadingText: 'Saving invoice',
    children: 'Save invoice',
    onClick: fn(),
  },
  play: async ({ args, canvasElement }) => {
    const canvas = within(canvasElement);
    const button = canvas.getByRole('button');

    await expect(button).toHaveAttribute('aria-busy', 'true');
    await expect(button).toHaveAttribute('aria-disabled', 'true');
    await expect(canvas.getByRole('status')).toHaveTextContent('Saving invoice');

    await userEvent.click(button);
    button.focus();
    await userEvent.keyboard('{Enter}');
    await userEvent.keyboard(' ');
    await expect(args.onClick).not.toHaveBeenCalled();
  },
};

export const SoftDisabled: Story = {
  args: {
    softDisabled: true,
    children: 'Export audit log',
    onClick: fn(),
  },
  play: async ({ args, canvasElement }) => {
    const canvas = within(canvasElement);
    const button = canvas.getByRole('button', { name: 'Export audit log' });

    await userEvent.tab();
    await expect(button).toHaveFocus();
    await expect(button).toHaveAttribute('aria-disabled', 'true');
    await expect(button).not.toBeDisabled();

    await userEvent.click(button);
    await userEvent.keyboard('{Enter}');
    await userEvent.keyboard(' ');
    await expect(args.onClick).not.toHaveBeenCalled();
  },
};

export const HardDisabled: Story = {
  args: {
    disabled: true,
    children: 'Archive project',
    onClick: fn(),
  },
  play: async ({ canvasElement }) => {
    const canvas = within(canvasElement);
    const button = canvas.getByRole('button', { name: 'Archive project' });
    await expect(button).toBeDisabled();
  },
};

export const FullWidth: Story = {
  parameters: {
    layout: 'padded',
  },
  args: {
    fullWidth: true,
    children: 'Confirm payment',
  },
};
