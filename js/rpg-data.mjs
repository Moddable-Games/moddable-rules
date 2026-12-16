// Records of one rpg-manifest category, wherever its data file keeps them.
//
// arrayKey is a path into the file: "monsters", "tables[0].entries", or none
// for a file that is itself the array. Most data files wrap their records with
// licence and attribution, so reading only bare arrays (as the search index once
// did) silently drops every such hub.
export function resolveArrayKey(data, arrayKey) {
  if (!arrayKey) return Array.isArray(data) ? data : [];
  let result = data;
  const parts = arrayKey.match(/[^.\[\]]+|\[\d+\]/g) || [];
  for (const part of parts) {
    if (result == null) return [];
    const indexMatch = part.match(/^\[(\d+)\]$/);
    result = indexMatch ? result[parseInt(indexMatch[1])] : result[part];
  }
  if (Array.isArray(result)) return result;
  // Some files key their records by id ({ face_danger: {...} }) rather than listing them
  if (result && typeof result === 'object') return Object.values(result).filter(v => v && typeof v === 'object');
  return [];
}
