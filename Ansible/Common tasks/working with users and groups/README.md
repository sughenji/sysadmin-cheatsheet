```table-of-contents
```

# add user to group

```bash
- name: add user sugo to wheel group
  ansible.builtin.user:
    name: sugo
    groups: wheel
```

