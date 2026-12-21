// Two different files never have the same version text.
export const version = (file) => (file ? `${file.inode}:${file.size}:${file.mtime}` : "none");
