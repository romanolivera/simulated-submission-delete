"use client";

interface TagFilterProps {
  tags: string[];
  activeTag: string | null;
  onSelect: (tag: string | null) => void;
}

export default function TagFilter({ tags, activeTag, onSelect }: TagFilterProps) {
  if (tags.length === 0) return null;

  return (
    <div className="flex gap-2 flex-wrap">
      <button
        onClick={() => onSelect(null)}
        className={`text-xs px-3 py-1 rounded-full border ${
          !activeTag ? "bg-gray-800 text-white" : "bg-white text-gray-700"
        }`}
      >
        All
      </button>
      {tags.map((tag) => (
        <button
          key={tag}
          onClick={() => onSelect(tag === activeTag ? null : tag)}
          className={`text-xs px-3 py-1 rounded-full border ${
            tag === activeTag ? "bg-blue-600 text-white" : "bg-white text-gray-700"
          }`}
        >
          {tag}
        </button>
      ))}
    </div>
  );
}
