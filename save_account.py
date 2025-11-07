from qiskit import IBMQ# If you want to execute your code on a quantum chip:
My_token = 'c567b07c654b9cbf667bb4f12ae349addf2fe80fb2bd66661809f8d5fd1d25bcf3be6309834bc658b6bae05dbcd21e940cc00aa8d4939bf7e23d5a40fdde61e1' # Paste your token here
# Authenticate an account and add for use during this session. Replace string argument with your private token.
IBMQ.enable_account(My_token)
# To store your credentials locally you can run:
IBMQ.save_account(My_token,overwrite=True)

my_provider = IBMQ.get_provider()
backend  = my_provider.get_backend('ibmq_qasm_simulator')
