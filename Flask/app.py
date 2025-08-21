# import asyncio
# from bacpypes3.local.device import LocalDeviceObject
# from bacpypes3.app import Application
# from bacpypes3.pdu import Address
# from bacpypes3.apdu import ReadPropertyRequest, ReadPropertyACK
# from bacpypes3.iocb import IOCB
# from bacpypes3.primitivedata import ObjectIdentifier
# from bacpypes3.constructeddata import ArrayOf
# import logging

# # Enable debugging for troubleshooting
# logging.basicConfig(level=logging.INFO)

# # Configuration
# LOCAL_IP = "192.168.0.116/24"  # Your computer's IP and subnet mask
# DEVICE_IP = "192.168.0.150:47808"  # Replace with simulator's IP and port
# DEVICE_ID = 1000  # Replace with simulator's device instance ID
# OBJECT_TYPE = "analogInput"  # Object type (e.g., analogInput for temperature)
# OBJECT_INSTANCE = 1  # Object instance number
# PROPERTY = "presentValue"  # Property to read (e.g., temperature)

# # Initialize local device
# this_device = LocalDeviceObject(
#     objectName="MyBACnetClient",
#     objectIdentifier=("device", 12345),  # Unique device ID for your client
#     maxApduLengthAccepted=1024,
#     segmentationSupported="segmentedBoth",
#     vendorIdentifier=15,
# )

# # Create BACnet application
# this_application = Application(this_device, LOCAL_IP)

# async def read_property(address, obj_type, obj_inst, prop_id):
#     try:
#         # Build the read property request
#         request = ReadPropertyRequest(
#             destination=Address(address),
#             objectIdentifier=ObjectIdentifier((obj_type, obj_inst)),
#             propertyIdentifier=prop_id,
#         )

#         # Create an IOCB to handle the request
#         iocb = IOCB(request)
        
#         # Send the request
#         this_application.submit(iocb)
        
#         # Wait for the response (timeout after 5 seconds)
#         await asyncio.wait_for(iocb.ioEvent.wait(), timeout=5.0)
        
#         if iocb.ioError:
#             raise Exception(f"Error: {iocb.ioError}")
        
#         # Extract the value from the response
#         response = iocb.ioResponse
#         if not isinstance(response, ReadPropertyACK):
#             raise Exception("Did not receive ReadPropertyACK")
        
#         return response.propertyValue.cast_out(float)  # Assuming presentValue is a float
#     except asyncio.TimeoutError:
#         raise Exception("Timeout waiting for response from device")

# async def discover_devices():
#     try:
#         # Send a Who-Is request to discover devices
#         iocb = this_application.who_is()
#         await asyncio.wait_for(iocb.ioEvent.wait(), timeout=5.0)
        
#         if iocb.ioError:
#             raise Exception(f"Error in Who-Is: {iocb.ioError}")
        
#         # Print discovered devices
#         for i_am in iocb.ioResponse:
#             print(f"Found device: {i_am.pduSource}, Device ID: {i_am.deviceIdentifier[1]}")
#     except asyncio.TimeoutError:
#         raise Exception("Timeout during device discovery")

# async def main():
#     try:
#         # Discover devices to confirm simulator presence
#         print("Discovering devices...")
#         await discover_devices()
        
#         # Read the property
#         print(f"Reading {PROPERTY} from {OBJECT_TYPE}:{OBJECT_INSTANCE} at {DEVICE_IP}")
#         value = await read_property(DEVICE_IP, OBJECT_TYPE, OBJECT_INSTANCE, PROPERTY)
#         print(f"Value: {value}")
        
#     except Exception as e:
#         print(f"Error: {e}")
    
#     finally:
#         # Clean up
#         this_application.close()

# # Run the application
# if __name__ == "__main__":
#     asyncio.run(main())