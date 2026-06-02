#### Memory architecture
<img width="1081" height="248" alt="obraz" src="https://github.com/user-attachments/assets/e3cd0bca-b6b9-432e-9fd8-573dec6b4ec9" />


#### Memory context

To reduce the danger of memory leaks, PostgreSQL has implemented its own memory management system: memory contexts. Memory contexts are chunks of memory that can grow on demand. You never directly malloc() memory in PostgreSQL, but you request memory from a memory context. If necessary, PostgreSQL will extend the memory context.

The big advantage of memory contexts is that you can delete them, which frees all the memory at once. That means that you don't have to keep track of all your memory allocations. Simply make sure that you allocate memory in a memory context with the appropriate lifespan, and there is no danger of memory leaking past the end of that lifespan. For example, the PostgreSQL query executor will create an ExecutorState context before it starts processing a statement. If you need memory, you simply allocate it in that memory context. The executor will delete the ExecutorState when it is done, and there is no danger that any memory can leak past the end of the query execution.


##### Global Memory Contexts as a tree
TopMemoryContext*
• PostmasterContext
• CacheMemoryContext*
• MessageContext
• TopTransactionContext
  • CurTransactionContext*
    • PortalContext*
    • ErrorContext*