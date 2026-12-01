import { useUiLanguage } from '../../contexts/UiLanguageContext';

const destinations = [
  ['portal', 'Equi-Node Portal'],
  ['analysis', 'Daily Stock Analysis'],
  ['terminal', 'Quant Terminal'],
  ['monitor', 'PM Monitor'],
  ['portfolio', 'PortfolioIQ'],
] as const;

export type WorkspaceLinks = Partial<Record<typeof destinations[number][0], string>>;

export function WorkspaceSelect({ links, className }: { links: WorkspaceLinks; className: string }) {
  const { language } = useUiLanguage();
  const name = language === 'zh' ? '工作区' : 'Workspace';
  if (!links.portal) return null;
  return (
    <select
      aria-label={name}
      className={`${className} h-10 cursor-pointer rounded-xl border border-border bg-card px-2 text-xs font-semibold text-foreground focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-primary`}
      value=""
      onChange={event => {
        const key = destinations.find(([id]) => id === event.target.value)?.[0];
        if (key && links[key]) window.location.assign(links[key]);
      }}
    >
      <option value="" disabled>{name}</option>
      {destinations.map(([id, title]) => links[id] && <option key={id} value={id}>{title}</option>)}
    </select>
  );
}
