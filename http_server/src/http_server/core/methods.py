from enum import Enum, StrEnum

"""
	all http methods taken from https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods
	GET

		The GET method requests a representation of the specified resource. Requests using GET should only retrieve data and should not contain a request content.
	HEAD

		The HEAD method asks for a response identical to a GET request, but without a response body.
	POST

		The POST method submits an entity to the specified resource, often causing a change in state or side effects on the server.
	PUT

		The PUT method replaces all current representations of the target resource with the request content.
	DELETE

		The DELETE method deletes the specified resource.
	CONNECT

		The CONNECT method establishes a tunnel to the server identified by the target resource.
	OPTIONS

		The OPTIONS method describes the communication options for the target resource.
	TRACE

		The TRACE method performs a message loop-back test along the path to the target resource.
	PATCH

		The PATCH method applies partial modifications to a resource.

"""
class HttpMethod(StrEnum):
	GET = "GET"
	POST = "POST"
	PUT = "PUT"
	DELETE = "DELETE"
	PATCH = "PATCH"
	HEAD = "HEAD"
	OPTIONS = "OPTIONS"
	CONNECT = "CONNECT"
	TRACE = "TRACE"